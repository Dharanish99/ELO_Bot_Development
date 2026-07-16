
import pygame
import math
from typing import Tuple

BLINK_DURATION = 0.15
BLINK_INTERVAL = 4.0


class FocusState:
    def __init__(self, eye_radius: float, eye_separation: float):
        self.eye_radius = eye_radius
        self.eye_separation = eye_separation
        self.time = 0.0
        self.last_blink_time = 0.0
        self.is_blinking = False
        self.blink_start_time = 0.0
        self.target_x = 0.5
        self.target_y = 0.5
        self.current_x = 0.0
        self.current_y = 0.0

    def reset(self):
        self.time = 0.0
        self.last_blink_time = 0.0
        self.is_blinking = False
        self.blink_start_time = 0.0
        self.target_x = 0.5
        self.target_y = 0.5
        self.current_x = 0.0
        self.current_y = 0.0

    def set_look_at(self, x: float, y: float):
        self.target_x = x
        self.target_y = y

    def update(self, dt: float):
        self.time += dt

        # Smoothly interpolate to target
        lerp = 0.1
        self.current_x += (self.target_x * 20 - 10 - self.current_x) * lerp
        self.current_y += (self.target_y * 20 - 10 - self.current_y) * lerp

        if not self.is_blinking and self.time - self.last_blink_time >= BLINK_INTERVAL:
            self.is_blinking = True
            self.blink_start_time = self.time
        elif self.is_blinking and self.time - self.blink_start_time >= BLINK_DURATION:
            self.is_blinking = False
            self.last_blink_time = self.time

    def get_eye_positions(self) -> Tuple[Tuple[float, float], Tuple[float, float]]:
        return (
            (-self.eye_separation / 2 + self.current_x, self.current_y),
            (self.eye_separation / 2 + self.current_x, self.current_y)
        )

    def get_eye_scales(self) -> Tuple[float, float]:
        if self.is_blinking:
            progress = (self.time - self.blink_start_time) / BLINK_DURATION
            if progress < 0.5:
                scale = 1.0 - 2.0 * progress
            else:
                scale = 2.0 * (progress - 0.5)
            return (scale, scale)
        return (1.0, 1.0)

    def draw(self, surface: pygame.Surface, center: Tuple[int, int]):
        left_pos, right_pos = self.get_eye_positions()
        left_scale, right_scale = self.get_eye_scales()

        left_center = (int(center[0] + left_pos[0]), int(center[1] + left_pos[1]))
        right_center = (int(center[0] + right_pos[0]), int(center[1] + right_pos[1]))

        left_radius = self.eye_radius
        right_radius = self.eye_radius

        if left_scale < 0.01:
            left_scale = 0.01
        if right_scale < 0.01:
            right_scale = 0.01

        left_rect = pygame.Rect(
            left_center[0] - left_radius,
            left_center[1] - left_radius * left_scale,
            left_radius * 2,
            left_radius * 2 * left_scale
        )
        pygame.draw.ellipse(surface, (255, 255, 255), left_rect)

        right_rect = pygame.Rect(
            right_center[0] - right_radius,
            right_center[1] - right_radius * right_scale,
            right_radius * 2,
            right_radius * 2 * right_scale
        )
        pygame.draw.ellipse(surface, (255, 255, 255), right_rect)

