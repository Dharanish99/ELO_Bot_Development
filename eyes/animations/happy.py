
import pygame
import math
from typing import Tuple

BLINK_DURATION = 0.15
BLINK_INTERVAL = 1.5


class HappyState:
    def __init__(self, eye_radius: float, eye_separation: float):
        self.eye_radius = eye_radius
        self.eye_separation = eye_separation
        self.time = 0.0
        self.last_blink_time = 0.0
        self.is_blinking = False
        self.blink_start_time = 0.0

    def reset(self):
        self.time = 0.0
        self.last_blink_time = 0.0
        self.is_blinking = False
        self.blink_start_time = 0.0

    def update(self, dt: float):
        self.time += dt

        if not self.is_blinking and self.time - self.last_blink_time >= BLINK_INTERVAL:
            self.is_blinking = True
            self.blink_start_time = self.time
        elif self.is_blinking and self.time - self.blink_start_time >= BLINK_DURATION:
            self.is_blinking = False
            self.last_blink_time = self.time

    def get_eye_positions(self) -> Tuple[Tuple[float, float], Tuple[float, float]]:
        nod = abs(math.sin(self.time * 3.0)) * 5.0
        return (
            (-self.eye_separation / 2, -nod),
            (self.eye_separation / 2, -nod)
        )

    def draw(self, surface: pygame.Surface, center: Tuple[int, int]):
        left_pos, right_pos = self.get_eye_positions()

        left_center = (int(center[0] + left_pos[0]), int(center[1] + left_pos[1]))
        right_center = (int(center[0] + right_pos[0]), int(center[1] + right_pos[1]))

        left_rect = pygame.Rect(
            left_center[0] - self.eye_radius,
            left_center[1] - self.eye_radius,
            self.eye_radius * 2,
            self.eye_radius * 2
        )
        pygame.draw.arc(surface, (255, 255, 255), left_rect, math.pi, 2 * math.pi, 8)

        right_rect = pygame.Rect(
            right_center[0] - self.eye_radius,
            right_center[1] - self.eye_radius,
            self.eye_radius * 2,
            self.eye_radius * 2
        )
        pygame.draw.arc(surface, (255, 255, 255), right_rect, math.pi, 2 * math.pi, 8)

