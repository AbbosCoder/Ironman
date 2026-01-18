"""
Hand Tracking moduli - MediaPipe yordamida qo'lni kuzatish
"""

import cv2
import mediapipe as mp
import numpy as np
from config import *


class HandTracker:
    """
    Qo'l va barmoqlarni real-time kuzatuvchi klass
    MediaPipe Hands API'sidan foydalanadi
    """

    def __init__(self):
        """Hand Tracker'ni ishga tushirish"""
        # MediaPipe Hands modulini yuklash
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,  # Video uchun
            max_num_hands=MAX_NUM_HANDS,
            min_detection_confidence=MIN_DETECTION_CONFIDENCE,
            min_tracking_confidence=MIN_TRACKING_CONFIDENCE
        )

        # MediaPipe chizish vositalari
        self.mp_draw = mp.solutions.drawing_utils
        self.mp_drawing_styles = mp.solutions.drawing_styles

        # Avvalgi gesture holatini saqlash (smooth animation uchun)
        self.prev_pinch_distance = None
        self.is_pinching = False

    def find_hands(self, frame, draw=True):
        """
        Kadrda qo'llarni topish

        Args:
            frame: Kamera kadri (BGR format)
            draw: Qo'l skeleton'ini chizish kerakmi

        Returns:
            results: MediaPipe natijasi
            frame: Qayta ishlangan kadr
        """
        # BGR'dan RGB'ga o'tkazish (MediaPipe RGB bilan ishlaydi)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Qo'llarni aniqlash
        results = self.hands.process(rgb_frame)

        # Agar qo'llar topilgan bo'lsa va chizish kerak bo'lsa
        if results.multi_hand_landmarks and draw:
            for hand_landmarks in results.multi_hand_landmarks:
                # Futuristik stil bilan qo'l skeleton'ini chizish
                self.mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    self.mp_hands.HAND_CONNECTIONS,
                    self.mp_drawing_styles.get_default_hand_landmarks_style(),
                    self.mp_drawing_styles.get_default_hand_connections_style()
                )

        return results, frame

    def get_finger_positions(self, results, frame_width, frame_height):
        """
        Barmoq uchlarining pozitsiyasini olish

        Args:
            results: MediaPipe natijasi
            frame_width: Kadr kengligi
            frame_height: Kadr balandligi

        Returns:
            list: Barmoq pozitsiyalari ro'yxati
        """
        fingers_data = []

        if not results.multi_hand_landmarks:
            return fingers_data

        for hand_idx, hand_landmarks in enumerate(results.multi_hand_landmarks):
            # Bosh barmoq (Thumb) - landmark 4
            thumb_tip = hand_landmarks.landmark[4]
            # Ko'rsatkich barmoq (Index) - landmark 8
            index_tip = hand_landmarks.landmark[8]
            # O'rta barmoq (Middle) - landmark 12
            middle_tip = hand_landmarks.landmark[12]

            # Normallashtirilgan koordinatalarni piksel koordinatalariga o'tkazish
            thumb_pos = (int(thumb_tip.x * frame_width),
                        int(thumb_tip.y * frame_height))
            index_pos = (int(index_tip.x * frame_width),
                        int(index_tip.y * frame_height))
            middle_pos = (int(middle_tip.x * frame_width),
                         int(middle_tip.y * frame_height))

            fingers_data.append({
                'hand_index': hand_idx,
                'thumb': thumb_pos,
                'index': index_pos,
                'middle': middle_pos,
                'all_landmarks': hand_landmarks
            })

        return fingers_data

    def detect_pinch(self, thumb_pos, index_pos):
        """
        Pinch gesture'ni aniqlash (ikki barmoq yaqinlashuvi)

        Args:
            thumb_pos: Bosh barmoq pozitsiyasi (x, y)
            index_pos: Ko'rsatkich barmoq pozitsiyasi (x, y)

        Returns:
            tuple: (is_pinching, distance, pinch_center)
        """
        # Ikki barmoq orasidagi masofani hisoblash (Evklid masofasi)
        distance = np.sqrt(
            (thumb_pos[0] - index_pos[0])**2 +
            (thumb_pos[1] - index_pos[1])**2
        )

        # Pinch markazini hisoblash (ikki barmoq o'rtasi)
        pinch_center = (
            (thumb_pos[0] + index_pos[0]) // 2,
            (thumb_pos[1] + index_pos[1]) // 2
        )

        # Agar masofa threshold'dan kichik bo'lsa - pinch
        is_pinching = distance < PINCH_THRESHOLD

        return is_pinching, distance, pinch_center

    def detect_zoom_gesture(self, current_distance):
        """
        Zoom in/out gesture'ni aniqlash

        Args:
            current_distance: Hozirgi pinch masofasi

        Returns:
            str: 'zoom_in', 'zoom_out', yoki None
        """
        if self.prev_pinch_distance is None:
            self.prev_pinch_distance = current_distance
            return None

        # Masofa farqini hisoblash
        distance_change = current_distance - self.prev_pinch_distance

        gesture = None

        # Agar masofa katta bo'lib borsa - zoom in (kattalashtirish)
        if distance_change > ZOOM_SENSITIVITY:
            gesture = 'zoom_in'
        # Agar masofa kichik bo'lib borsa - zoom out (kichraytirish)
        elif distance_change < -ZOOM_SENSITIVITY:
            gesture = 'zoom_out'

        # Hozirgi masofani saqlash
        self.prev_pinch_distance = current_distance

        return gesture

    def reset_zoom_tracking(self):
        """Zoom kuzatuvini qayta boshlash (masalan, pinch tugaganda)"""
        self.prev_pinch_distance = None

    def draw_finger_tips(self, frame, fingers_data):
        """
        Barmoq uchlarini futuristik stil bilan chizish

        Args:
            frame: Kadr
            fingers_data: Barmoq ma'lumotlari
        """
        for finger_info in fingers_data:
            # Thumb - ko'k doira
            cv2.circle(frame, finger_info['thumb'], 8, COLOR_BLUE, -1)
            cv2.circle(frame, finger_info['thumb'], 12, COLOR_CYAN, 2)

            # Index - pushti doira
            cv2.circle(frame, finger_info['index'], 8, COLOR_MAGENTA, -1)
            cv2.circle(frame, finger_info['index'], 12, COLOR_MAGENTA, 2)

            # Middle - yashil doira
            cv2.circle(frame, finger_info['middle'], 8, COLOR_GREEN, -1)
            cv2.circle(frame, finger_info['middle'], 12, COLOR_GREEN, 2)

    def draw_pinch_line(self, frame, thumb_pos, index_pos, is_pinching):
        """
        Pinch gesture uchun chiziq chizish

        Args:
            frame: Kadr
            thumb_pos: Bosh barmoq pozitsiyasi
            index_pos: Ko'rsatkich barmoq pozitsiyasi
            is_pinching: Pinch holatidami
        """
        # Rang va qalinlikni pinch holatiga qarab tanlash
        color = COLOR_YELLOW if is_pinching else COLOR_CYAN
        thickness = 3 if is_pinching else 1

        # Chiziq chizish
        cv2.line(frame, thumb_pos, index_pos, color, thickness)

    def cleanup(self):
        """Resurslarni bo'shatish"""
        self.hands.close()
