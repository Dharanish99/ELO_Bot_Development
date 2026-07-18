

import pygame
import sys
import argparse
import math
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from typing import Tuple, Dict, Any
from bus import BusClient

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 480
FPS = 30
TRANSITION_DURATION = 0.4  # seconds
MAIN_COLOR = (0, 229, 195)  # Bright cyan (#00E5C3)
BLACK = (0, 0, 0)


def ease_in_out(t):
    if t < 0.5:
        return 2 * t * t
    return 1 - math.pow(-2 * t + 2, 2) / 2


def lerp(a, b, t):
    return a + (b - a) * t


def lerp_tuple(a, b, t):
    return (lerp(a[0], b[0], t), lerp(a[1], b[1], t))


def draw_thick_arc(surface, color, center, radius, start_angle, end_angle, thickness):
    num_points = 30
    points = []
    angle_step = (end_angle - start_angle) / (num_points - 1)
    for i in range(num_points):
        angle = start_angle + i * angle_step
        x = center[0] + radius * math.cos(angle)
        y = center[1] + radius * math.sin(angle)
        points.append((int(x), int(y)))
    
    # Draw line segments
    for i in range(len(points) - 1):
        pygame.draw.line(surface, color, points[i], points[i + 1], thickness)
    
    # Draw circles at each point to round caps
    circle_radius = thickness // 2
    for point in points:
        pygame.draw.circle(surface, color, point, circle_radius)


def draw_thick_line(surface, color, start, end, thickness):
    pygame.draw.line(surface, color, start, end, thickness)
    circle_radius = thickness // 2
    pygame.draw.circle(surface, color, start, circle_radius)
    pygame.draw.circle(surface, color, end, circle_radius)


def draw_glow(surface, draw_func, center, *args, **kwargs):
    glow_layers = [
        (12, 20),
        (8, 40),
        (4, 80),
    ]
    temp_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    for thickness_offset, alpha in glow_layers:
        glow_color = (*MAIN_COLOR, alpha)
        if "thickness" in kwargs:
            kwargs["thickness"] += thickness_offset
            draw_func(temp_surface, glow_color, center, *args, **kwargs)
            kwargs["thickness"] -= thickness_offset
    surface.blit(temp_surface, (0, 0))


def draw_filled_rounded_rect(surface, color, rect, corner_radius):
    rect = pygame.Rect(rect)
    pygame.draw.rect(surface, color, rect.inflate(-2*corner_radius, 0))
    pygame.draw.rect(surface, color, rect.inflate(0, -2*corner_radius))
    pygame.draw.circle(surface, color, rect.topleft, corner_radius)
    pygame.draw.circle(surface, color, rect.topright, corner_radius)
    pygame.draw.circle(surface, color, rect.bottomleft, corner_radius)
    pygame.draw.circle(surface, color, rect.bottomright, corner_radius)


# Define emotion parameters with detailed shape info - all entries have all possible keys
EMOTION_PARAMS = {
    "neutral": {
        "eye_type": "line",
        "eye_length": 60,
        "eye_radius": 40,  # default
        "eye_thickness": 12,
        "eye_offset_y": 0,
        "mouth_type": "line",
        "mouth_length": 100,
        "mouth_radius": 60,  # default
        "mouth_width": 120,  # default
        "mouth_height": 30,  # default
        "mouth_thickness": 10,
        "mouth_offset_y": 0,
    },
    "calm": {
        "eye_type": "line",
        "eye_length": 55,
        "eye_radius": 40,
        "eye_thickness": 12,
        "eye_offset_y": 0,
        "mouth_type": "line",
        "mouth_length": 95,
        "mouth_radius": 60,
        "mouth_width": 120,
        "mouth_height": 30,
        "mouth_thickness": 10,
        "mouth_offset_y": 0,
    },
    "happy": {
        "eye_type": "arc_up",
        "eye_length": 60,  # default
        "eye_radius": 40,
        "eye_thickness": 12,
        "eye_offset_y": 0,
        "mouth_type": "filled_stadium",
        "mouth_length": 100,  # default
        "mouth_radius": 60,
        "mouth_width": 120,
        "mouth_height": 30,
        "mouth_thickness": 10,
        "mouth_offset_y": 0,
    },
    "sad": {
        "eye_type": "arc_down",
        "eye_length": 60,
        "eye_radius": 40,
        "eye_thickness": 12,
        "eye_offset_y": 0,
        "mouth_type": "arc_down",
        "mouth_length": 100,
        "mouth_radius": 60,
        "mouth_width": 120,
        "mouth_height": 30,
        "mouth_thickness": 10,
        "mouth_offset_y": 0,
    },
    "angry": {
        "eye_type": "angle",
        "eye_length": 50,
        "eye_radius": 40,
        "eye_thickness": 14,
        "eye_offset_y": 0,
        "mouth_type": "line",
        "mouth_length": 80,
        "mouth_radius": 60,
        "mouth_width": 120,
        "mouth_height": 30,
        "mouth_thickness": 10,
        "mouth_offset_y": 0,
    },
    "surprised": {
        "eye_type": "filled_circle",
        "eye_length": 60,
        "eye_radius": 45,
        "eye_thickness": 0,
        "eye_offset_y": 0,
        "mouth_type": "filled_oval",
        "mouth_length": 100,
        "mouth_radius": 60,
        "mouth_width": 50,
        "mouth_height": 60,
        "mouth_thickness": 10,
        "mouth_offset_y": 0,
    },
    "fearful": {
        "eye_type": "filled_circle",
        "eye_length": 60,
        "eye_radius": 30,
        "eye_thickness": 0,
        "eye_offset_y": 0,
        "mouth_type": "line",
        "mouth_length": 70,
        "mouth_radius": 60,
        "mouth_width": 120,
        "mouth_height": 30,
        "mouth_thickness": 10,
        "mouth_offset_y": 0,
    },
    "focus": {
        "eye_type": "line",
        "eye_length": 60,
        "eye_radius": 40,
        "eye_thickness": 12,
        "eye_offset_y": 0,
        "mouth_type": "line",
        "mouth_length": 100,
        "mouth_radius": 60,
        "mouth_width": 120,
        "mouth_height": 30,
        "mouth_thickness": 10,
        "mouth_offset_y": 0,
    }
}

# Contextual state parameters
CONTEXTUAL_PARAMS = {
    "idle": {},
    "listening": {},
    "thinking": {}
}


class EyeEngine:
    def __init__(self, use_bus=False):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Robot Face")
        self.clock = pygame.time.Clock()

        # Eye calculations
        margin = 0.15
        usable_width = SCREEN_WIDTH * (1 - 2 * margin)
        usable_height = SCREEN_HEIGHT * (1 - 2 * margin)

        self.eye_radius = min(usable_width / 4, usable_height / 2)
        self.eye_separation = usable_width / 2 + 30
        self.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

        # Current and target parameters
        self.current_params = EMOTION_PARAMS["neutral"].copy()
        self.target_params = EMOTION_PARAMS["neutral"].copy()
        self.transition_progress = 1.0  # 0 = start, 1 = complete

        # Look-at tracking
        self.current_look_at = (0.5, 0.5)
        self.deadband = 0.05

        # Emotion tracking
        self.face_present = False
        self.confidence_threshold = 0.7
        self.emotion_to_state = {
            "happy": "happy",
            "sad": "sad",
            "angry": "angry",
            "surprised": "surprised",
            "fearful": "fearful",
            "disgusted": "calm",
            "neutral": "calm"
        }

        # Contextual state
        self.contextual_state = "idle"
        self.contextual_time = 0.0

        # Blinking
        self.time = 0.0
        self.last_blink_time = 0.0
        self.is_blinking = False
        self.blink_start_time = 0.0
        self.BLINK_DURATION = 0.2
        self.BLINK_INTERVAL = 4.0

        if use_bus:
            self.bus_client = BusClient()
            self.bus_client.subscribe("vision", self._handle_vision_message)
            self.bus_client.subscribe("emotion", self._handle_emotion_message)

    def set_state(self, state):
        if state in EMOTION_PARAMS:
            self.target_params = EMOTION_PARAMS[state].copy()
            # Initialize any missing keys in current_params with target's values
            for key in self.target_params:
                if key not in self.current_params:
                    self.current_params[key] = self.target_params[key]
            self.transition_progress = 0.0
        elif state in CONTEXTUAL_PARAMS:
            self.contextual_state = state

    def blink(self):
        pass

    def look_at(self, x, y):
        dx = abs(x - self.current_look_at[0])
        dy = abs(y - self.current_look_at[1])
        if dx > self.deadband or dy > self.deadband:
            self.current_look_at = (x, y)

    def _handle_vision_message(self, payload):
        self.face_present = payload.get('face_present', False)
        if self.face_present:
            face_center = payload.get('face_center', [0.5, 0.5])
            self.look_at(face_center[0], face_center[1])
        else:
            self.set_state("calm")
    
    def _handle_emotion_message(self, payload):
        if not self.face_present:
            return
        label = payload.get('label', 'neutral')
        confidence = payload.get('confidence', 0.0)
        if confidence >= self.confidence_threshold:
            state = self.emotion_to_state.get(label, 'calm')
            self.set_state(state)

    def _update_blinking(self, dt):
        if not self.is_blinking and self.time - self.last_blink_time >= self.BLINK_INTERVAL:
            self.is_blinking = True
            self.blink_start_time = self.time
        elif self.is_blinking and self.time - self.blink_start_time >= self.BLINK_DURATION:
            self.is_blinking = False
            self.last_blink_time = self.time

    def _get_blink_scale(self):
        if self.is_blinking:
            progress = (self.time - self.blink_start_time) / self.BLINK_DURATION
            if progress < 0.5:
                return 1.0 - 2.0 * progress
            else:
                return 2.0 * (progress - 0.5)
        return 1.0

    def _interpolate_params(self):
        if self.transition_progress < 1.0:
            t = ease_in_out(self.transition_progress)
            for key in self.target_params:  # Iterate over target keys to make sure we don't miss any
                if key in self.current_params:
                    if isinstance(self.current_params[key], (float, int)):
                        self.current_params[key] = lerp(self.current_params[key], self.target_params[key], t)
                    else:
                        if t >= 0.5:
                            self.current_params[key] = self.target_params[key]
                else:
                    # If current_params doesn't have the key, add it
                    self.current_params[key] = self.target_params[key]

    def _draw_eye(self, surface, center, params, blink_scale, look_at, is_right_eye=False):
        eye_type = params["eye_type"]
        thickness = int(params["eye_thickness"] * blink_scale)
        
        # Calculate look-at offset
        look_offset_x = (look_at[0] - 0.5) * self.eye_radius * 0.2
        look_offset_y = (look_at[1] - 0.5) * self.eye_radius * 0.2
        adjusted_center = (center[0] + look_offset_x, center[1] + look_offset_y)
        
        if eye_type == "line":
            eye_length = params["eye_length"]
            start = (int(adjusted_center[0] - eye_length/2), int(adjusted_center[1]))
            end = (int(adjusted_center[0] + eye_length/2), int(adjusted_center[1]))
            draw_glow(surface, lambda s, c, _, a, b, t: draw_thick_line(s, c, a, b, t), adjusted_center, start, end, thickness)
            draw_thick_line(surface, MAIN_COLOR, start, end, thickness)
        
        elif eye_type == "arc_up":
            eye_radius = params["eye_radius"]
            draw_glow(surface, lambda s, c, _, r, sa, ea, t: draw_thick_arc(s, c, adjusted_center, r, sa, ea, t), adjusted_center, eye_radius, math.pi * 1.2, math.pi * 1.8, thickness)
            draw_thick_arc(surface, MAIN_COLOR, adjusted_center, eye_radius, math.pi * 1.2, math.pi * 1.8, thickness)
        
        elif eye_type == "arc_down":
            eye_radius = params["eye_radius"]
            draw_glow(surface, lambda s, c, _, r, sa, ea, t: draw_thick_arc(s, c, adjusted_center, r, sa, ea, t), adjusted_center, eye_radius, math.pi * 0.2, math.pi * 0.8, thickness)
            draw_thick_arc(surface, MAIN_COLOR, adjusted_center, eye_radius, math.pi * 0.2, math.pi * 0.8, thickness)
        
        elif eye_type == "angle":
            eye_length = params["eye_length"]
            angle = math.pi * 0.3
            if is_right_eye:
                p1 = (adjusted_center[0] - eye_length * math.cos(angle), adjusted_center[1] - eye_length * math.sin(angle))
                p2 = (adjusted_center[0] + eye_length * math.cos(angle), adjusted_center[1] + eye_length * math.sin(angle))
            else:
                p1 = (adjusted_center[0] - eye_length * math.cos(angle), adjusted_center[1] + eye_length * math.sin(angle))
                p2 = (adjusted_center[0] + eye_length * math.cos(angle), adjusted_center[1] - eye_length * math.sin(angle))
            draw_glow(surface, lambda s, c, _, a, b, t: draw_thick_line(s, c, a, b, t), adjusted_center, (int(p1[0]), int(p1[1])), (int(p2[0]), int(p2[1])), thickness)
            draw_thick_line(surface, MAIN_COLOR, (int(p1[0]), int(p1[1])), (int(p2[0]), int(p2[1])), thickness)
        
        elif eye_type == "filled_circle":
            eye_radius = params["eye_radius"]
            # Draw glow
            temp_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            pygame.draw.circle(temp_surface, (*MAIN_COLOR, 80), (int(adjusted_center[0]), int(adjusted_center[1])), int(eye_radius + 12))
            pygame.draw.circle(temp_surface, (*MAIN_COLOR, 40), (int(adjusted_center[0]), int(adjusted_center[1])), int(eye_radius + 8))
            pygame.draw.circle(temp_surface, (*MAIN_COLOR, 20), (int(adjusted_center[0]), int(adjusted_center[1])), int(eye_radius + 4))
            surface.blit(temp_surface, (0, 0))
            # Draw main circle
            pygame.draw.circle(surface, MAIN_COLOR, (int(adjusted_center[0]), int(adjusted_center[1])), int(eye_radius))

    def _draw_mouth(self, surface, center, params):
        mouth_type = params["mouth_type"]
        mouth_y = center[1] + self.eye_radius + 50
        
        if self.contextual_state in ["listening", "speaking"]:
            points = []
            wave_freq = 8.0
            wave_amp = 10.0
            num_points = 50
            mouth_length = 120
            for i in range(num_points):
                t = i / (num_points - 1)
                x = center[0] - mouth_length/2 + t * mouth_length
                y = mouth_y + math.sin(self.time * wave_freq + t * 6) * wave_amp
                points.append((int(x), int(y)))
            if len(points) >= 2:
                # Glow
                temp_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
                for i in range(len(points) - 1):
                    pygame.draw.line(temp_surface, (*MAIN_COLOR, 80), points[i], points[i+1], 10 + 12)
                    pygame.draw.line(temp_surface, (*MAIN_COLOR, 40), points[i], points[i+1], 10 + 8)
                    pygame.draw.line(temp_surface, (*MAIN_COLOR, 20), points[i], points[i+1], 10 + 4)
                for point in points:
                    pygame.draw.circle(temp_surface, (*MAIN_COLOR, 80), point, (10 + 12)//2)
                    pygame.draw.circle(temp_surface, (*MAIN_COLOR, 40), point, (10 + 8)//2)
                    pygame.draw.circle(temp_surface, (*MAIN_COLOR, 20), point, (10 + 4)//2)
                surface.blit(temp_surface, (0, 0))
                # Main
                for i in range(len(points) - 1):
                    pygame.draw.line(surface, MAIN_COLOR, points[i], points[i+1], 10)
                for point in points:
                    pygame.draw.circle(surface, MAIN_COLOR, point, 5)
        
        elif mouth_type == "line":
            mouth_length = params["mouth_length"]
            thickness = params["mouth_thickness"]
            start = (int(center[0] - mouth_length/2), int(mouth_y))
            end = (int(center[0] + mouth_length/2), int(mouth_y))
            draw_glow(surface, lambda s, c, _, a, b, t: draw_thick_line(s, c, a, b, t), center, start, end, int(thickness))
            draw_thick_line(surface, MAIN_COLOR, start, end, int(thickness))
        
        elif mouth_type == "filled_stadium":
            mouth_width = params["mouth_width"]
            mouth_height = params["mouth_height"]
            # Draw upward curved stadium shape
            points = []
            for i in range(50):
                t = i / 49
                x = center[0] - mouth_width/2 + t * mouth_width
                y_offset = (math.sin(t * math.pi)) * 15
                points.append((int(x), int(mouth_y + y_offset)))
            # Glow
            temp_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            for offset in [12, 8, 4]:
                temp_points = [(x, y + offset) for x, y in points] + [(x, y - offset) for x, y in reversed(points)]
                if len(temp_points) >= 3:
                    pygame.draw.polygon(temp_surface, (*MAIN_COLOR, 20 if offset == 4 else 40 if offset == 8 else 80), temp_points)
            surface.blit(temp_surface, (0, 0))
            # Main
            if len(points) >= 3:
                pygame.draw.polygon(surface, MAIN_COLOR, points + [(x, y - 20) for x, y in reversed(points)])
        
        elif mouth_type == "arc_down":
            mouth_radius = params["mouth_radius"]
            thickness = params["mouth_thickness"]
            draw_glow(surface, lambda s, c, _, r, sa, ea, t: draw_thick_arc(s, c, (center[0], mouth_y), r, sa, ea, t), center, mouth_radius, math.pi * 0.2, math.pi * 0.8, int(thickness))
            draw_thick_arc(surface, MAIN_COLOR, (center[0], mouth_y), mouth_radius, math.pi * 0.2, math.pi * 0.8, int(thickness))
        
        elif mouth_type == "filled_oval":
            mouth_width = params["mouth_width"]
            mouth_height = params["mouth_height"]
            mouth_rect = pygame.Rect(
                center[0] - mouth_width/2,
                mouth_y - mouth_height/2,
                mouth_width,
                mouth_height
            )
            # Glow
            temp_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            pygame.draw.ellipse(temp_surface, (*MAIN_COLOR, 80), mouth_rect.inflate(24, 24))
            pygame.draw.ellipse(temp_surface, (*MAIN_COLOR, 40), mouth_rect.inflate(16, 16))
            pygame.draw.ellipse(temp_surface, (*MAIN_COLOR, 20), mouth_rect.inflate(8, 8))
            surface.blit(temp_surface, (0, 0))
            # Main
            pygame.draw.ellipse(surface, MAIN_COLOR, mouth_rect)

    def _draw_contextual(self, surface, center):
        if self.contextual_state == "thinking":
            dot_radius = 6
            spacing = 20
            base_y = center[1] - self.eye_radius - 50
            for i in range(3):
                pulse = (math.sin(self.contextual_time * 3 + i * 1.5) + 1) / 2
                y = base_y - pulse * 10
                x = center[0] + (i - 1) * spacing
                pygame.draw.circle(surface, MAIN_COLOR, (int(x), int(y)), int(dot_radius * (0.5 + pulse * 0.5)))

    def run_forever(self, cycle_demo=False, full_demo=False):
        states = ["calm", "happy", "sad", "angry", "surprised", "fearful"]
        contextual_states = ["idle", "thinking", "listening"]
        state_idx = 0
        contextual_idx = 0
        state_time = 0.0
        contextual_time = 0.0
        STATE_DURATION = 3.0

        while True:
            dt = self.clock.tick(FPS) / 1000.0
            self.time += dt
            self.contextual_time += dt

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            if full_demo:
                state_time += dt
                contextual_time += dt
                if state_time >= STATE_DURATION:
                    state_idx = (state_idx + 1) % len(states)
                    self.set_state(states[state_idx])
                    state_time = 0.0
                if contextual_time >= STATE_DURATION * 2:
                    contextual_idx = (contextual_idx + 1) % len(contextual_states)
                    self.set_state(contextual_states[contextual_idx])
                    contextual_time = 0.0
            elif cycle_demo:
                state_time += dt
                if state_time >= STATE_DURATION:
                    state_idx = (state_idx + 1) % len(states)
                    self.set_state(states[state_idx])
                    state_time = 0.0

            # Update transition
            if self.transition_progress < 1.0:
                self.transition_progress += dt / TRANSITION_DURATION
                if self.transition_progress > 1.0:
                    self.transition_progress = 1.0
                self._interpolate_params()

            # Update blinking
            self._update_blinking(dt)

            # Draw
            self.screen.fill(BLACK)

            blink_scale = self._get_blink_scale()
            left_center = (int(self.center[0] - self.eye_separation / 2), int(self.center[1] + self.current_params["eye_offset_y"]))
            right_center = (int(self.center[0] + self.eye_separation / 2), int(self.center[1] + self.current_params["eye_offset_y"]))

            self._draw_eye(self.screen, left_center, self.current_params, blink_scale, self.current_look_at, is_right_eye=False)
            self._draw_eye(self.screen, right_center, self.current_params, blink_scale, self.current_look_at, is_right_eye=True)
            self._draw_mouth(self.screen, self.center, self.current_params)
            self._draw_contextual(self.screen, self.center)

            pygame.display.flip()


def main():
    parser = argparse.ArgumentParser(description="Robot Face Display Engine")
    parser.add_argument("--demo", action="store_true", help="Run basic emotion demo")
    parser.add_argument("--full-demo", action="store_true", help="Run full demo with emotions and contextual states")
    parser.add_argument("--bus", action="store_true", help="Connect to vision bus")
    args = parser.parse_args()

    engine = EyeEngine(use_bus=args.bus)
    engine.run_forever(cycle_demo=args.demo, full_demo=args.full_demo)


if __name__ == "__main__":
    main()

