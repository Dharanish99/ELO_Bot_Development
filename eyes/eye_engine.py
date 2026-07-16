
import pygame
import sys
import argparse
import math
import sys
sys.path.insert(0, '..')  # Add parent directory to path to import bus
import threading
from typing import Tuple
from animations.idle import IdleState
from animations.listening import ListeningState
from animations.thinking import ThinkingState
from animations.speaking import SpeakingState
from animations.happy import HappyState
from animations.caring import CaringState
from animations.sad import SadState
from animations.sleepy import SleepyState
from animations.surprised import SurprisedState
from animations.focus import FocusState
from bus import BusClient

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 480
FPS = 30


class EyeEngine:
    def __init__(self, use_bus=False):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Robot Eyes")
        self.clock = pygame.time.Clock()

        # Eye calculations: ~15% margin on 800x480
        margin = 0.15
        usable_width = SCREEN_WIDTH * (1 - 2 * margin)
        usable_height = SCREEN_HEIGHT * (1 - 2 * margin)

        self.eye_radius = min(usable_width / 4, usable_height / 2)
        self.eye_separation = usable_width / 2 + 30
        self.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

        self.current_state = None
        self.idle_state = IdleState(self.eye_radius, self.eye_separation)
        self.listening_state = ListeningState(self.eye_radius, self.eye_separation)
        self.thinking_state = ThinkingState(self.eye_radius, self.eye_separation)
        self.speaking_state = SpeakingState(self.eye_radius, self.eye_separation)
        self.happy_state = HappyState(self.eye_radius, self.eye_separation)
        self.caring_state = CaringState(self.eye_radius, self.eye_separation)
        self.sad_state = SadState(self.eye_radius, self.eye_separation)
        self.sleepy_state = SleepyState(self.eye_radius, self.eye_separation)
        self.surprised_state = SurprisedState(self.eye_radius, self.eye_separation)
        self.focus_state = FocusState(self.eye_radius, self.eye_separation)
        self.set_state("calm")

        # Look-at tracking with deadband
        self.current_look_at = (0.5, 0.5)
        self.deadband = 0.05  # ±5%

        if use_bus:
            self.bus_client = BusClient()
            self.bus_client.subscribe("vision", self._handle_vision_message)

    def set_state(self, state: str) -> None:
        state_map = {
            "calm": self.idle_state,
            "listening": self.listening_state,
            "thinking": self.thinking_state,
            "speaking": self.speaking_state,
            "happy": self.happy_state,
            "caring": self.caring_state,
            "sad": self.sad_state,
            "sleepy": self.sleepy_state,
            "surprised": self.surprised_state,
            "focus": self.focus_state
        }
        if state in state_map:
            self.current_state = state_map[state]
            self.current_state.reset()
        else:
            self.current_state = self.idle_state
            self.current_state.reset()

    def blink(self) -> None:
        pass

    def look_at(self, x: float, y: float) -> None:
        # Check deadband before updating
        dx = abs(x - self.current_look_at[0])
        dy = abs(y - self.current_look_at[1])
        if dx > self.deadband or dy > self.deadband:
            self.current_look_at = (x, y)
            if hasattr(self.current_state, 'set_look_at'):
                self.current_state.set_look_at(x, y)

    def _handle_vision_message(self, payload):
        face_present = payload.get('face_present', False)
        if face_present:
            self.set_state("focus")
            face_center = payload.get('face_center', [0.5, 0.5])
            self.look_at(face_center[0], face_center[1])
        else:
            self.set_state("calm")

    def run_forever(self, cycle_demo: bool = False) -> None:
        states = ["calm", "listening", "thinking", "speaking", "happy",
                  "caring", "sad", "sleepy", "surprised", "focus"]
        state_idx = 0
        state_time = 0.0
        STATE_DURATION = 3.0

        while True:
            dt = self.clock.tick(FPS) / 1000.0

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            if cycle_demo:
                state_time += dt
                if state_time >= STATE_DURATION:
                    state_idx = (state_idx + 1) % len(states)
                    self.set_state(states[state_idx])
                    state_time = 0.0
                # For focus state in demo, make it look around
                if states[state_idx] == "focus":
                    t = state_time / STATE_DURATION
                    x = 0.5 + 0.5 * math.sin(t * math.pi * 4)
                    y = 0.5 + 0.5 * math.cos(t * math.pi * 3)
                    self.look_at(x, y)

            if self.current_state:
                self.current_state.update(dt)

            self.screen.fill((0, 0, 0))
            if self.current_state:
                self.current_state.draw(self.screen, self.center)

            pygame.display.flip()


def main():
    parser = argparse.ArgumentParser(description="Robot Eye Display Engine")
    parser.add_argument("--demo", action="store_true", help="Run demo mode")
    parser.add_argument("--bus", action="store_true", help="Connect to vision bus")
    args = parser.parse_args()

    engine = EyeEngine(use_bus=args.bus)
    engine.run_forever(cycle_demo=args.demo)


if __name__ == "__main__":
    main()

