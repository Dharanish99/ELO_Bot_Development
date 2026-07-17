
import socket
import threading
import json
import struct
import sys

HOST = '127.0.0.1'
PORT = 65432

def send_message(sock, message_dict):
    # Length-prefixed message format: 4-byte unsigned int (big-endian) + JSON bytes
    message_bytes = json.dumps(message_dict).encode('utf-8')
    length_prefix = struct.pack('>I', len(message_bytes))  # >I = big-endian unsigned int
    sock.sendall(length_prefix + message_bytes)

def receive_message(sock):
    # First read 4 bytes for the length prefix
    length_prefix = sock.recv(4)
    if not length_prefix:
        return None
    message_length = struct.unpack('>I', length_prefix)[0]
    # Then read exactly message_length bytes
    message_bytes = b''
    while len(message_bytes) < message_length:
        chunk = sock.recv(message_length - len(message_bytes))
        if not chunk:
            return None
        message_bytes += chunk
    return json.loads(message_bytes.decode('utf-8'))

class BusServer:
    def __init__(self):
        self.subscribers = {}  # topic -> list of sockets
        self.lock = threading.Lock()

    def handle_client(self, conn, addr):
        print(f"Connected: {addr}")
        try:
            while True:
                message = receive_message(conn)
                if not message:
                    break
                msg_type = message.get('type')
                if msg_type == 'subscribe':
                    topic = message['topic']
                    with self.lock:
                        if topic not in self.subscribers:
                            self.subscribers[topic] = []
                        self.subscribers[topic].append(conn)
                        print(f"Subscribed to {topic}: {addr}")
                elif msg_type == 'publish':
                    topic = message['topic']
                    payload = message['payload']
                    self._broadcast(topic, payload)
        except Exception as e:
            print(f"Error handling client {addr}: {e}")
        finally:
            self._remove_client(conn)
            print(f"Disconnected: {addr}")

    def _remove_client(self, conn):
        with self.lock:
            for topic in list(self.subscribers.keys()):
                if conn in self.subscribers[topic]:
                    self.subscribers[topic].remove(conn)
                    if not self.subscribers[topic]:
                        del self.subscribers[topic]

    def _broadcast(self, topic, payload):
        broadcast_msg = {'topic': topic, 'payload': payload}
        with self.lock:
            # Iterate over a copy of the list to avoid issues if a client disconnects mid-iteration
            for conn in list(self.subscribers.get(topic, [])):
                try:
                    send_message(conn, broadcast_msg)
                except Exception as e:
                    print(f"Error broadcasting to client: {e}")
                    self._remove_client(conn)

    def start(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            s.bind((HOST, PORT))
            s.listen()
            print(f"Bus server running on {HOST}:{PORT}")
            while True:
                conn, addr = s.accept()
                t = threading.Thread(target=self.handle_client, args=(conn, addr))
                t.daemon = True
                t.start()

class BusClient:
    def __init__(self):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.connect((HOST, PORT))
        self.callbacks = {}  # topic -> list of callbacks
        self.lock = threading.Lock()
        self.receive_thread = threading.Thread(target=self._receive_loop, daemon=True)
        self.receive_thread.start()

    def subscribe(self, topic, callback):
        with self.lock:
            if topic not in self.callbacks:
                self.callbacks[topic] = []
            self.callbacks[topic].append(callback)
        subscribe_msg = {'type': 'subscribe', 'topic': topic}
        send_message(self.sock, subscribe_msg)

    def publish(self, topic, payload):
        publish_msg = {'type': 'publish', 'topic': topic, 'payload': payload}
        send_message(self.sock, publish_msg)

    def _receive_loop(self):
        try:
            while True:
                message = receive_message(self.sock)
                if not message:
                    break
                topic = message['topic']
                payload = message['payload']
                with self.lock:
                    for callback in self.callbacks.get(topic, []):
                        try:
                            callback(payload)
                        except Exception as e:
                            print(f"Error in callback: {e}")
        except Exception as e:
            print(f"Error receiving messages: {e}")

if __name__ == '__main__':
    server = BusServer()
    server.start()
