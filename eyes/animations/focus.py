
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
        self.target_norm_x = 0.5  # normalized target (0-1)
        self.target_norm_y = 0.5
        self.current_norm_x = 0.5  # current normalized position
        self.current_norm_y = 0.5
        self.pupil_radius = eye_radius * 0.3  # 30% of eye radius for pupil size

    def reset(self):
        self.time = 0.0
        self.last_blink_time = 0.0
        self.is_blinking = False
        self.blink_start_time = 0.0
        self.target_norm_x = 0.5
        self.target_norm_y = 0.5
        self.current_norm_x = 0.5
        self.current_norm_y = 0.5

    def set_look_at(self, x: float, y: float):
        self.target_norm_x = x
        self.target_norm_y = y

    def update(self, dt: float):
        self.time += dt

        # Smoothly interpolate to target (lerp)
        lerp_factor = 0.15
        self.current_norm_x += (self.target_norm_x - self.current_norm_x) * lerp_factor
        self.current_norm_y += (self.target_norm_y - self.current_norm_y) * lerp_factor

        if not self.is_blinking and self.time - self.last_blink_time >= BLINK_INTERVAL:
            self.is_blinking = True
            self.blink_start_time = self.time
        elif self.is_blinking and self.time - self.blink_start_time >= BLINK_DURATION:
            self.is_blinking = False
            self.last_blink_time = self.time

    def get_eye_positions(self) -> Tuple[Tuple[float, float], Tuple[float, float]]:
        return (
            (-self.eye_separation / 2, 0.0),
            (self.eye_separation / 2, 0.0)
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

        # Calculate pixel positions of eye centers
        left_center = (int(center[0] + left_pos[0]), int(center[1] + left_pos[1]))
        right_center = (int(center[0] + right_pos[0]), int(center[1] + right_pos[1]))

        # Draw white parts of eyes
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

        # Now draw pupils if not blinking
        if not self.is_blinking:
            # Convert normalized look-at (0-1) to pixel offset from eye center
            # Max offset for pupils (so they don't go outside the eye)
            max_offset = self.eye_radius - self.pupil_radius
            pupil_offset_x = (self.current_norm_x - 0.5) * 2.0 * max_offset  # -1 to 1
            pupil_offset_y = (self.current_norm_y - 0.5) * 2.0 * max_offset

            left_pupil_center = (
                int(left_center[0] + pupil_offset_x),
                int(left_center[1] + pupil_offset_y)
            )
            right_pupil_center = (
                int(right_center[0] + pupil_offset_x),
                int(right_center[1] + pupil_offset_y)
            )
            pygame.draw.circle(surface, (0, 0, 0), left_pupil_center, int(self.pupil_radius))
            pygame.draw.circle(surface, (0, 0, 0), right_pupil_center, int(self.pupil_radius))
