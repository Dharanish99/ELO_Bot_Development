
import pygame
import math
from typing import Tuple

BLINK_DURATION = 0.4
BLINK_INTERVAL = 7.0


class SleepyState:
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
        sway = math.sin(self.time * 0.3) * 2.0
        return (
            (-self.eye_separation / 2, 3 + sway),
            (self.eye_separation / 2, 3 + sway)
        )

    def get_eye_scales(self) -> Tuple[float, float]:
        if self.is_blinking:
            progress = (self.time - self.blink_start_time) / BLINK_DURATION
            if progress < 0.25:
                scale = 0.5 - progress / 0.25 * 0.5
            elif progress < 0.75:
                scale = 0.0
            else:
                scale = (progress - 0.75) / 0.25 * 0.5
            return (scale, scale)
        return (0.5, 0.5)

    def draw(self, surface: pygame.Surface, center: Tuple[int, int]):
        left_pos, right_pos = self.get_eye_positions()
        left_scale, right_scale = self.get_eye_scales()

        left_center = (int(center[0] + left_pos[0]), int(center[1] + left_pos[1]))
        right_center = (int(center[0] + right_pos[0]), int(center[1] + right_pos[1]))

        left_radius = self.eye_radius
        right_radius = self.eye_radius

        if left_scale > 0.01:
            left_rect = pygame.Rect(
                left_center[0] - left_radius,
                left_center[1],
                left_radius * 2,
                left_radius * left_scale
            )
            pygame.draw.ellipse(surface, (255, 255, 255), left_rect)

        if right_scale > 0.01:
            right_rect = pygame.Rect(
                right_center[0] - right_radius,
                right_center[1],
                right_radius * 2,
                right_radius * right_scale
            )
            pygame.draw.ellipse(surface, (255, 255, 255), right_rect)

