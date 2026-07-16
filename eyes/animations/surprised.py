
import pygame
import math
from typing import Tuple


class SurprisedState:
    def __init__(self, eye_radius: float, eye_separation: float):
        self.eye_radius = eye_radius
        self.eye_separation = eye_separation
        self.time = 0.0

    def reset(self):
        self.time = 0.0

    def update(self, dt: float):
        self.time += dt

    def get_eye_positions(self) -> Tuple[Tuple[float, float], Tuple[float, float]]:
        return (
            (-self.eye_separation / 2, 0),
            (self.eye_separation / 2, 0)
        )

    def draw(self, surface: pygame.Surface, center: Tuple[int, int]):
        left_pos, right_pos = self.get_eye_positions()

        left_center = (int(center[0] + left_pos[0]), int(center[1] + left_pos[1]))
        right_center = (int(center[0] + right_pos[0]), int(center[1] + right_pos[1]))

        r = self.eye_radius * 1.3
        pygame.draw.circle(surface, (255, 255, 255), left_center, int(r))
        pygame.draw.circle(surface, (255, 255, 255), right_center, int(r))

