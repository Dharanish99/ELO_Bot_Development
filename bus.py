
import socket
import threading
import json
import sys

HOST = '127.0.0.1'
PORT = 65432


class BusServer:
    def __init__(self):
        self.subscribers = {}
        self.clients = []
        self.lock = threading.Lock()

    def handle_client(self, conn, addr):
        print(f"Connected: {addr}")
        try:
            while True:
                data = conn.recv(4096)
                if not data:
                    break
                try:
                    message = json.loads(data.decode('utf-8'))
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
                    print(f"Error handling message: {e}")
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
        message = json.dumps({'topic': topic, 'payload': payload}).encode('utf-8')
        with self.lock:
            for conn in self.subscribers.get(topic, []):
                try:
                    conn.sendall(message)
                except Exception as e:
                    print(f"Error broadcasting: {e}")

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
        self.callbacks = {}
        self.lock = threading.Lock()
        self.receive_thread = threading.Thread(target=self._receive_loop)
        self.receive_thread.daemon = True
        self.receive_thread.start()

    def subscribe(self, topic, callback):
        with self.lock:
            if topic not in self.callbacks:
                self.callbacks[topic] = []
            self.callbacks[topic].append(callback)
        msg = json.dumps({'type': 'subscribe', 'topic': topic}).encode('utf-8')
        self.sock.sendall(msg)

    def publish(self, topic, payload):
        msg = json.dumps({'type': 'publish', 'topic': topic, 'payload': payload}).encode('utf-8')
        self.sock.sendall(msg)

    def _receive_loop(self):
        while True:
            data = self.sock.recv(4096)
            if not data:
                break
            try:
                message = json.loads(data.decode('utf-8'))
                topic = message['topic']
                payload = message['payload']
                with self.lock:
                    for callback in self.callbacks.get(topic, []):
                        callback(payload)
            except Exception as e:
                print(f"Error receiving message: {e}")


if __name__ == '__main__':
    server = BusServer()
    server.start()

