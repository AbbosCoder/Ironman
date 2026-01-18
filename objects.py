"""
Virtual obyektlar moduli - ekranda boshqariladigan obyektlar
"""

import cv2
import numpy as np
import time
import math
from config import *


class VirtualObject:
    """
    Virtual obyekt klassi - boshqariluvchi vizual element
    """

    # Obyekt turlari
    CIRCLE = 'circle'
    SQUARE = 'square'
    HEXAGON = 'hexagon'
    TRIANGLE = 'triangle'

    def __init__(self, obj_id, x, y, obj_type=CIRCLE, size=DEFAULT_OBJECT_SIZE, color=COLOR_CYAN):
        """
        Obyektni yaratish

        Args:
            obj_id: Noyob identifikator
            x, y: Boshlang'ich pozitsiya
            obj_type: Obyekt turi
            size: Obyekt o'lchami
            color: Obyekt rangi (BGR)
        """
        self.id = obj_id
        self.x = x
        self.y = y
        self.obj_type = obj_type
        self.size = size
        self.color = color

        # Holat o'zgaruvchilari
        self.is_selected = False  # Tanlangan holat
        self.is_dragging = False  # Sudralyaptimi
        self.is_connected = False  # Boshqa obyekt bilan bog'langanmi

        # Animatsiya uchun
        self.pulse_phase = 0  # Pulse animatsiya fazasi
        self.glow_intensity = 0  # Glow intensivligi

        # Bog'lanishlar
        self.connections = []  # Bog'langan obyektlar ro'yxati

    def contains_point(self, px, py):
        """
        Nuqta obyekt ichidami deb tekshirish

        Args:
            px, py: Tekshiriladigan nuqta koordinatalari

        Returns:
            bool: True agar nuqta obyekt ichida bo'lsa
        """
        # Masofa hisoblash
        distance = np.sqrt((px - self.x)**2 + (py - self.y)**2)

        # Agar masofa radius ichida bo'lsa - True
        return distance < self.size

    def update_position(self, new_x, new_y):
        """
        Obyekt pozitsiyasini yangilash

        Args:
            new_x, new_y: Yangi koordinatalar
        """
        self.x = int(new_x)
        self.y = int(new_y)

    def scale(self, factor):
        """
        Obyektni masshtablash (zoom in/out)

        Args:
            factor: Masshtab koeffitsienti (1.0 - o'zgarmaydi, >1 - kattalashtirish, <1 - kichraytirish)
        """
        new_size = int(self.size * factor)

        # Minimal va maksimal chegaralarni tekshirish
        if MIN_OBJECT_SIZE <= new_size <= MAX_OBJECT_SIZE:
            self.size = new_size

    def connect_to(self, other_object):
        """
        Boshqa obyekt bilan bog'lanish

        Args:
            other_object: Bog'laniladigan obyekt
        """
        # Agar allaqachon bog'lanmagan bo'lsa
        if other_object.id not in [obj.id for obj in self.connections]:
            self.connections.append(other_object)
            other_object.connections.append(self)  # Ikki tomonlama bog'lanish

    def disconnect_from(self, other_object):
        """
        Boshqa obyekt bilan bog'lanishni uzish

        Args:
            other_object: Uziluvchi obyekt
        """
        self.connections = [obj for obj in self.connections if obj.id != other_object.id]
        other_object.connections = [obj for obj in other_object.connections if obj.id != self.id]

    def update_animation(self):
        """Animatsiya holatini yangilash"""
        # Pulse animatsiya (sin to'lqini)
        self.pulse_phase += PULSE_SPEED
        if self.pulse_phase > 2 * math.pi:
            self.pulse_phase -= 2 * math.pi

        # Glow intensivligini yangilash (tanlangan bo'lsa kuchayadi)
        if self.is_selected or self.is_dragging:
            self.glow_intensity = min(1.0, self.glow_intensity + 0.1)
        else:
            self.glow_intensity = max(0.0, self.glow_intensity - 0.05)

    def draw(self, frame):
        """
        Obyektni ekranda chizish

        Args:
            frame: OpenCV kadri
        """
        # Animatsiyani yangilash
        self.update_animation()

        # Pulse effekti (o'lchamni biroz o'zgartirish)
        pulse_size = self.size + int(5 * math.sin(self.pulse_phase)) if self.is_selected else self.size

        # Glow effekt uchun overlay yaratish
        overlay = frame.copy()

        # Obyekt turini chizish
        if self.obj_type == self.CIRCLE:
            self._draw_circle(overlay, pulse_size)
        elif self.obj_type == self.SQUARE:
            self._draw_square(overlay, pulse_size)
        elif self.obj_type == self.HEXAGON:
            self._draw_hexagon(overlay, pulse_size)
        elif self.obj_type == self.TRIANGLE:
            self._draw_triangle(overlay, pulse_size)

        # Glow effektini qo'shish (agar tanlangan bo'lsa)
        if self.glow_intensity > 0:
            # Blur qo'shish
            glow_layer = cv2.GaussianBlur(overlay, (GLOW_BLUR_SIZE, GLOW_BLUR_SIZE), 0)
            # Overlay bilan aralash (alpha blending)
            alpha = self.glow_intensity * GLOW_INTENSITY
            cv2.addWeighted(glow_layer, alpha, frame, 1.0, 0, frame)

        # Asosiy obyektni chizish
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)

        # Bog'lanishlarni chizish
        self._draw_connections(frame)

        # Obyekt ID'sini yozish (debug mode)
        if DEBUG_MODE:
            cv2.putText(frame, f"ID:{self.id}", (self.x - 20, self.y - self.size - 10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, COLOR_CYAN, 1)

    def _draw_circle(self, frame, size):
        """Aylana chizish"""
        # Ichki to'ldirilgan doira
        cv2.circle(frame, (self.x, self.y), size, self.color, -1)
        # Tashqi kontur
        cv2.circle(frame, (self.x, self.y), size + 3, COLOR_CYAN, 2)

    def _draw_square(self, frame, size):
        """Kvadrat chizish"""
        half_size = size
        top_left = (self.x - half_size, self.y - half_size)
        bottom_right = (self.x + half_size, self.y + half_size)
        # To'ldirilgan to'rtburchak
        cv2.rectangle(frame, top_left, bottom_right, self.color, -1)
        # Tashqi kontur
        cv2.rectangle(frame, top_left, bottom_right, COLOR_CYAN, 2)

    def _draw_hexagon(self, frame, size):
        """Olti burchak chizish"""
        points = []
        for i in range(6):
            angle = math.radians(60 * i)
            px = int(self.x + size * math.cos(angle))
            py = int(self.y + size * math.sin(angle))
            points.append([px, py])
        points = np.array(points, np.int32)
        # To'ldirilgan ko'pburchak
        cv2.fillPoly(frame, [points], self.color)
        # Tashqi kontur
        cv2.polylines(frame, [points], True, COLOR_CYAN, 2)

    def _draw_triangle(self, frame, size):
        """Uchburchak chizish"""
        points = np.array([
            [self.x, self.y - size],  # Yuqori uchi
            [self.x - size, self.y + size],  # Chap burchak
            [self.x + size, self.y + size]  # O'ng burchak
        ], np.int32)
        # To'ldirilgan uchburchak
        cv2.fillPoly(frame, [points], self.color)
        # Tashqi kontur
        cv2.polylines(frame, [points], True, COLOR_CYAN, 2)

    def _draw_connections(self, frame):
        """Boshqa obyektlar bilan bog'lanishlarni chizish"""
        for connected_obj in self.connections:
            # Animatsiyali chiziq chizish
            color = COLOR_YELLOW
            thickness = CONNECTION_LINE_WIDTH

            # Pulse effekti
            alpha = 0.5 + 0.3 * math.sin(self.pulse_phase)

            # Overlay yaratish
            overlay = frame.copy()
            cv2.line(overlay, (self.x, self.y), (connected_obj.x, connected_obj.y),
                    color, thickness)

            # Alpha blending
            cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)

            # Chiziq o'rtasida marker
            mid_x = (self.x + connected_obj.x) // 2
            mid_y = (self.y + connected_obj.y) // 2
            cv2.circle(frame, (mid_x, mid_y), 5, COLOR_YELLOW, -1)


class ObjectManager:
    """
    Barcha obyektlarni boshqaruvchi klass
    """

    def __init__(self, frame_width, frame_height):
        """
        Object Manager'ni yaratish

        Args:
            frame_width: Kadr kengligi
            frame_height: Kadr balandligi
        """
        self.objects = []
        self.frame_width = frame_width
        self.frame_height = frame_height
        self.selected_object = None  # Hozir tanlangan obyekt
        self.dragging_object = None  # Sudralayotgan obyekt

        # Boshlang'ich obyektlarni yaratish
        self._create_initial_objects()

    def _create_initial_objects(self):
        """Boshlang'ich obyektlarni yaratish"""
        # Turli rangdagi va shakldagi obyektlar
        object_configs = [
            {'type': VirtualObject.CIRCLE, 'color': COLOR_CYAN},
            {'type': VirtualObject.SQUARE, 'color': COLOR_MAGENTA},
            {'type': VirtualObject.HEXAGON, 'color': COLOR_GREEN},
            {'type': VirtualObject.TRIANGLE, 'color': COLOR_PURPLE},
        ]

        # Obyektlarni grid tarzida joylashtirish
        cols = 2
        rows = (INITIAL_OBJECT_COUNT + cols - 1) // cols

        margin = 100
        spacing_x = (self.frame_width - 2 * margin) // (cols + 1)
        spacing_y = (self.frame_height - 2 * margin) // (rows + 1)

        obj_id = 0
        for row in range(rows):
            for col in range(cols):
                if obj_id >= INITIAL_OBJECT_COUNT:
                    break

                x = margin + spacing_x * (col + 1)
                y = margin + spacing_y * (row + 1)

                config = object_configs[obj_id % len(object_configs)]

                obj = VirtualObject(
                    obj_id=obj_id,
                    x=x,
                    y=y,
                    obj_type=config['type'],
                    color=config['color']
                )

                self.objects.append(obj)
                obj_id += 1

    def find_object_at_point(self, x, y):
        """
        Berilgan nuqtada obyekt bormi tekshirish

        Args:
            x, y: Tekshiriladigan nuqta

        Returns:
            VirtualObject yoki None
        """
        # Teskarisi tartibda (yuqoridagi obyektlar birinchi)
        for obj in reversed(self.objects):
            if obj.contains_point(x, y):
                return obj
        return None

    def start_drag(self, x, y):
        """
        Obyektni sudralashni boshlash

        Args:
            x, y: Boshlang'ich nuqta

        Returns:
            bool: Obyekt topildi va drag boshlandi
        """
        obj = self.find_object_at_point(x, y)

        if obj:
            # Barcha obyektlarni unselect qilish
            for o in self.objects:
                o.is_selected = False

            # Tanlangan obyektni belgilash
            obj.is_selected = True
            obj.is_dragging = True
            self.selected_object = obj
            self.dragging_object = obj
            return True

        return False

    def update_drag(self, x, y):
        """
        Sudralayotgan obyektni yangilash

        Args:
            x, y: Yangi pozitsiya
        """
        if self.dragging_object:
            self.dragging_object.update_position(x, y)

    def stop_drag(self):
        """Sudralashni to'xtatish"""
        if self.dragging_object:
            self.dragging_object.is_dragging = False

            # Yaqin obyektlarni qidirish (connect qilish uchun)
            self._check_for_connections(self.dragging_object)

            self.dragging_object = None

    def scale_selected_object(self, factor):
        """
        Tanlangan obyektni masshtablash

        Args:
            factor: Masshtab koeffitsienti
        """
        if self.selected_object:
            self.selected_object.scale(factor)

    def _check_for_connections(self, obj):
        """
        Obyekt yaqinida boshqa obyektlar bormi tekshirish va bog'lash

        Args:
            obj: Tekshiriladigan obyekt
        """
        for other_obj in self.objects:
            if other_obj.id == obj.id:
                continue

            # Masofani hisoblash
            distance = np.sqrt(
                (obj.x - other_obj.x)**2 +
                (obj.y - other_obj.y)**2
            )

            # Agar yaqin bo'lsa - bog'lash
            if distance < CONNECT_THRESHOLD:
                obj.connect_to(other_obj)

    def draw_all(self, frame):
        """
        Barcha obyektlarni chizish

        Args:
            frame: OpenCV kadri
        """
        for obj in self.objects:
            obj.draw(frame)

    def get_selected_object(self):
        """Tanlangan obyektni olish"""
        return self.selected_object

    def deselect_all(self):
        """Barcha obyektlarni unselect qilish"""
        for obj in self.objects:
            obj.is_selected = False
        self.selected_object = None
