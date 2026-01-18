"""
Futuristik UI Renderer - Iron Man uslubidagi interfeys
"""

import cv2
import numpy as np 
import time
from config import *


class FuturisticUI:
    """
    Iron Man uslubidagi futuristik interfeys
    """

    def __init__(self, frame_width, frame_height):
        """
        UI yaratish

        Args:
            frame_width: Kadr kengligi
            frame_height: Kadr balandligi
        """
        self.width = frame_width
        self.height = frame_height

        # FPS hisoblash uchun
        self.fps_counter = 0
        self.fps_start_time = time.time()
        self.current_fps = 0

        # Animatsiya vaqti
        self.animation_time = 0

    def draw_hud(self, frame, gesture_info=None):
        """
        Head-Up Display (HUD) chizish

        Args:
            frame: OpenCV kadri
            gesture_info: Gesture ma'lumotlari (dict)
        """
        # Yarim shaffof overlay yaratish
        overlay = frame.copy()

        # Yuqori panel (header)
        self._draw_header_panel(overlay)

        # Chap panel (instructions)
        self._draw_instructions_panel(overlay)

        # O'ng panel (status)
        self._draw_status_panel(overlay, gesture_info)

        # Overlay'ni asosiy kadrga qo'shish (alpha blending)
        cv2.addWeighted(overlay, PANEL_ALPHA, frame, 1 - PANEL_ALPHA, 0, frame)

        # FPS ko'rsatish
        if SHOW_FPS:
            self._draw_fps(frame)

        # Animatsiya vaqtini yangilash
        self.animation_time += 0.05

    def _draw_header_panel(self, overlay):
        """Yuqori panel - sarlavha"""
        # To'rtburchak chizish
        cv2.rectangle(overlay, (0, 0), (self.width, 60), (0, 0, 0), -1)

        # Kontur (neon effekt)
        cv2.rectangle(overlay, (0, 0), (self.width, 60), COLOR_CYAN, 2)

        # Sarlavha matni
        title = "IRON MAN - HOLOGRAPHIC INTERFACE"
        cv2.putText(overlay, title, (self.width // 2 - 350, 40),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.0, COLOR_CYAN, 2)

        # Dekorativ chiziqlar
        cv2.line(overlay, (50, 30), (150, 30), COLOR_MAGENTA, 2)
        cv2.line(overlay, (self.width - 150, 30), (self.width - 50, 30), COLOR_MAGENTA, 2)

    def _draw_instructions_panel(self, overlay):
        """Chap panel - ko'rsatmalar"""
        panel_x = 10
        panel_y = 70
        panel_width = 350
        panel_height = 250

        # Panel foni
        cv2.rectangle(overlay, (panel_x, panel_y),
                     (panel_x + panel_width, panel_y + panel_height),
                     (0, 0, 0), -1)

        # Kontur
        cv2.rectangle(overlay, (panel_x, panel_y),
                     (panel_x + panel_width, panel_y + panel_height),
                     COLOR_CYAN, 2)

        # Sarlavha
        cv2.putText(overlay, "GESTURES:", (panel_x + 10, panel_y + 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, COLOR_YELLOW, 2)

        # Ko'rsatmalar
        instructions = [
            "PINCH + DRAG: Move object",
            "PINCH + SPREAD: Zoom In",
            "PINCH + SQUEEZE: Zoom Out",
            "DRAG NEAR: Auto-Connect",
            "",
            "Hand tracking: ACTIVE"
        ]

        y_offset = panel_y + 60
        for instruction in instructions:
            cv2.putText(overlay, instruction, (panel_x + 15, y_offset),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLOR_CYAN, 1)
            y_offset += 30

    def _draw_status_panel(self, overlay, gesture_info):
        """O'ng panel - holat ma'lumotlari"""
        panel_width = 300
        panel_height = 200
        panel_x = self.width - panel_width - 10
        panel_y = 70

        # Panel foni
        cv2.rectangle(overlay, (panel_x, panel_y),
                     (panel_x + panel_width, panel_y + panel_height),
                     (0, 0, 0), -1)

        # Kontur
        cv2.rectangle(overlay, (panel_x, panel_y),
                     (panel_x + panel_width, panel_y + panel_height),
                     COLOR_MAGENTA, 2)

        # Sarlavha
        cv2.putText(overlay, "STATUS:", (panel_x + 10, panel_y + 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, COLOR_YELLOW, 2)

        # Holat ma'lumotlari
        y_offset = panel_y + 60

        # Gesture holati
        if gesture_info:
            # Pinch holati
            pinch_status = "ACTIVE" if gesture_info.get('is_pinching', False) else "INACTIVE"
            pinch_color = COLOR_GREEN if gesture_info.get('is_pinching', False) else COLOR_MAGENTA

            cv2.putText(overlay, f"Pinch: {pinch_status}", (panel_x + 15, y_offset),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, pinch_color, 1)
            y_offset += 30

            # Zoom holati
            zoom_gesture = gesture_info.get('zoom_gesture', 'None')
            if zoom_gesture == 'zoom_in':
                zoom_text = "ZOOM IN"
                zoom_color = COLOR_GREEN
            elif zoom_gesture == 'zoom_out':
                zoom_text = "ZOOM OUT"
                zoom_color = COLOR_YELLOW
            else:
                zoom_text = "NONE"
                zoom_color = COLOR_CYAN

            cv2.putText(overlay, f"Zoom: {zoom_text}", (panel_x + 15, y_offset),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, zoom_color, 1)
            y_offset += 30

            # Drag holati
            is_dragging = gesture_info.get('is_dragging', False)
            drag_status = "DRAGGING" if is_dragging else "IDLE"
            drag_color = COLOR_YELLOW if is_dragging else COLOR_CYAN

            cv2.putText(overlay, f"Action: {drag_status}", (panel_x + 15, y_offset),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, drag_color, 1)
            y_offset += 30

            # Tanlangan obyekt
            selected_obj = gesture_info.get('selected_object', None)
            if selected_obj:
                cv2.putText(overlay, f"Selected: Object {selected_obj.id}",
                           (panel_x + 15, y_offset),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLOR_GREEN, 1)
            else:
                cv2.putText(overlay, "Selected: None",
                           (panel_x + 15, y_offset),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLOR_CYAN, 1)

    def _draw_fps(self, frame):
        """FPS ko'rsatish"""
        # FPS hisoblash
        self.fps_counter += 1
        elapsed = time.time() - self.fps_start_time

        if elapsed > 1.0:  # Har sekundda yangilash
            self.current_fps = self.fps_counter / elapsed
            self.fps_counter = 0
            self.fps_start_time = time.time()

        # FPS matnini chizish
        fps_text = f"FPS: {int(self.current_fps)}"
        cv2.putText(frame, fps_text, (self.width - 120, self.height - 20),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, COLOR_GREEN, 2)

    def draw_gesture_feedback(self, frame, gesture_type, position):
        """
        Gesture uchun vizual feedback

        Args:
            frame: OpenCV kadri
            gesture_type: Gesture turi ('pinch', 'zoom_in', 'zoom_out')
            position: Gesture pozitsiyasi (x, y)
        """
        if gesture_type == 'pinch':
            # Pinch uchun animatsiyali doira
            radius = int(20 + 10 * np.sin(self.animation_time))
            cv2.circle(frame, position, radius, COLOR_YELLOW, 2)
            cv2.circle(frame, position, radius - 5, COLOR_YELLOW, 1)

        elif gesture_type == 'zoom_in':
            # Zoom in uchun kengayuvchi doiralar
            for i in range(3):
                radius = int(30 + i * 15 + 10 * np.sin(self.animation_time + i))
                cv2.circle(frame, position, radius, COLOR_GREEN, 2)

            # "+" belgisi
            size = 15
            cv2.line(frame, (position[0] - size, position[1]),
                    (position[0] + size, position[1]), COLOR_GREEN, 3)
            cv2.line(frame, (position[0], position[1] - size),
                    (position[0], position[1] + size), COLOR_GREEN, 3)

        elif gesture_type == 'zoom_out':
            # Zoom out uchun torayuvchi doiralar
            for i in range(3):
                radius = int(50 - i * 10 + 5 * np.sin(self.animation_time + i))
                cv2.circle(frame, position, radius, COLOR_MAGENTA, 2)

            # "-" belgisi
            size = 15
            cv2.line(frame, (position[0] - size, position[1]),
                    (position[0] + size, position[1]), COLOR_MAGENTA, 3)

    def draw_grid_background(self, frame):
        """
        Futuristik grid fon

        Args:
            frame: OpenCV kadri
        """
        # Vertikal chiziqlar
        spacing = 50
        for x in range(0, self.width, spacing):
            # Alpha bilan chizish
            alpha = 0.1
            overlay = frame.copy()
            cv2.line(overlay, (x, 0), (x, self.height), COLOR_CYAN, 1)
            cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)

        # Gorizontal chiziqlar
        for y in range(0, self.height, spacing):
            alpha = 0.1
            overlay = frame.copy()
            cv2.line(overlay, (0, y), (self.width, y), COLOR_CYAN, 1)
            cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)

    def show_startup_animation(self):
        """
        Ilova ishga tushganda ko'rsatiladigan animatsiya
        (Kelajakda implement qilish mumkin)
        """
        pass
