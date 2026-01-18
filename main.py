"""
IRON MAN HOLOGRAPHIC INTERFACE
================================
Asosiy dastur - barcha modullarni birlashtiruvchi main loop

Muallif: Expert Python Developer
Versiya: 1.0
"""

import cv2
import numpy as np
import sys
from hand_tracking import HandTracker
from objects import ObjectManager
from ui_renderer import FuturisticUI
from config import *


class IronManInterface:
    """
    Asosiy dastur klassi - barcha komponentlarni boshqaradi
    """

    def __init__(self):
        """Interfeys komponentlarini initsializatsiya qilish"""
        print("🚀 Iron Man Holographic Interface ishga tushmoqda...")

        # Kamerani ochish
        self.cap = cv2.VideoCapture(0)

        if not self.cap.isOpened():
            print("❌ XATO: Kamera ochilmadi!")
            print("Kamera ulangan va ishlab turganini tekshiring.")
            sys.exit(1)

        # Kamera sozlamalarini o'rnatish
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAMERA_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAMERA_HEIGHT)
        self.cap.set(cv2.CAP_PROP_FPS, CAMERA_FPS)

        # Haqiqiy kamera o'lchamlarini olish
        self.frame_width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.frame_height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        print(f"✅ Kamera ochildi: {self.frame_width}x{self.frame_height}")

        # Komponentlarni yaratish
        print("📦 Modullar yuklanmoqda...")

        # Hand Tracker
        self.hand_tracker = HandTracker()
        print("  ✓ Hand Tracker yuklandi")

        # Object Manager
        self.object_manager = ObjectManager(self.frame_width, self.frame_height)
        print("  ✓ Object Manager yuklandi")

        # UI Renderer
        self.ui = FuturisticUI(self.frame_width, self.frame_height)
        print("  ✓ UI Renderer yuklandi")

        # Holat o'zgaruvchilari
        self.is_running = True
        self.prev_pinch_state = False  # Avvalgi pinch holati
        self.pinch_start_pos = None  # Pinch boshlangan pozitsiya

        print("\n✨ Tayyor! Ilovadan foydalanish uchun qo'lingizni ko'rsating.")
        print("❌ Chiqish uchun 'Q' tugmasini bosing.\n")

    def process_frame(self, frame):
        """
        Har bir kadrni qayta ishlash - asosiy logika

        Args:
            frame: Kamera kadri

        Returns:
            processed_frame: Qayta ishlangan kadr
        """
        # Kadrni horizontal flip qilish (oyna effekti)
        frame = cv2.flip(frame, 1)

        # Qo'llarni aniqlash
        results, frame = self.hand_tracker.find_hands(frame, draw=True)

        # Barmoq pozitsiyalarini olish
        fingers_data = self.hand_tracker.get_finger_positions(
            results, self.frame_width, self.frame_height
        )

        # Gesture ma'lumotlarini saqlash (UI uchun)
        gesture_info = {
            'is_pinching': False,
            'zoom_gesture': None,
            'is_dragging': False,
            'selected_object': None
        }

        # Agar qo'l topilgan bo'lsa
        if fingers_data:
            # Birinchi qo'lni olish (bir qo'l bilan ishlash)
            hand_data = fingers_data[0]
            thumb_pos = hand_data['thumb']
            index_pos = hand_data['index']

            # Pinch gesture'ni aniqlash
            is_pinching, pinch_distance, pinch_center = self.hand_tracker.detect_pinch(
                thumb_pos, index_pos
            )

            gesture_info['is_pinching'] = is_pinching

            # Pinch chiziqni chizish
            self.hand_tracker.draw_pinch_line(frame, thumb_pos, index_pos, is_pinching)

            # Pinch hodisalarini boshqarish
            if is_pinching and not self.prev_pinch_state:
                # Pinch boshlandi
                self._on_pinch_start(pinch_center)
                self.pinch_start_pos = pinch_center

            elif is_pinching and self.prev_pinch_state:
                # Pinch davom etmoqda
                self._on_pinch_hold(pinch_center, pinch_distance)

                # Zoom gesture'ni tekshirish
                zoom_gesture = self.hand_tracker.detect_zoom_gesture(pinch_distance)
                gesture_info['zoom_gesture'] = zoom_gesture

                if zoom_gesture:
                    self._on_zoom_gesture(zoom_gesture, pinch_center)

            elif not is_pinching and self.prev_pinch_state:
                # Pinch tugadi
                self._on_pinch_release()
                self.pinch_start_pos = None
                self.hand_tracker.reset_zoom_tracking()

            # Avvalgi holatni saqlash
            self.prev_pinch_state = is_pinching

            # Barmoq uchlarini chizish
            self.hand_tracker.draw_finger_tips(frame, fingers_data)

            # Gesture feedback chizish
            if is_pinching:
                self.ui.draw_gesture_feedback(frame, 'pinch', pinch_center)

            # Drag holati
            if self.object_manager.dragging_object:
                gesture_info['is_dragging'] = True

        else:
            # Qo'l yo'q - barcha holatlabni reset qilish
            self.prev_pinch_state = False
            self.pinch_start_pos = None
            self.hand_tracker.reset_zoom_tracking()
            self.object_manager.stop_drag()

        # Tanlangan obyektni gesture_info'ga qo'shish
        gesture_info['selected_object'] = self.object_manager.get_selected_object()

        # Obyektlarni chizish
        self.object_manager.draw_all(frame)

        # HUD (UI) chizish
        self.ui.draw_hud(frame, gesture_info)

        return frame

    def _on_pinch_start(self, position):
        """
        Pinch boshlanganda chaqiriladigan funksiya

        Args:
            position: Pinch pozitsiyasi (x, y)
        """
        # Obyektni tanlashga harakat qilish
        x, y = position
        self.object_manager.start_drag(x, y)

    def _on_pinch_hold(self, position, distance):
        """
        Pinch davom etayotganda chaqiriladigan funksiya

        Args:
            position: Hozirgi pinch pozitsiyasi
            distance: Pinch masofasi
        """
        # Agar obyekt sudralayotgan bo'lsa - pozitsiyasini yangilash
        x, y = position
        self.object_manager.update_drag(x, y)

    def _on_pinch_release(self):
        """
        Pinch tugaganda chaqiriladigan funksiya
        """
        # Drag'ni to'xtatish
        self.object_manager.stop_drag()

    def _on_zoom_gesture(self, gesture_type, position):
        """
        Zoom gesture aniqlanganda chaqiriladigan funksiya

        Args:
            gesture_type: 'zoom_in' yoki 'zoom_out'
            position: Gesture pozitsiyasi
        """
        # Zoom factor
        if gesture_type == 'zoom_in':
            factor = 1.05  # 5% kattalashtirish
        elif gesture_type == 'zoom_out':
            factor = 0.95  # 5% kichraytirish
        else:
            return

        # Tanlangan obyektni masshtablash
        self.object_manager.scale_selected_object(factor)

    def run(self):
        """
        Asosiy dastur sikli - main loop
        """
        while self.is_running:
            # Kadrni o'qish
            success, frame = self.cap.read()

            if not success:
                print("⚠️ Kadr o'qilmadi, davom ettirilmoqda...")
                continue

            # Kadrni qayta ishlash
            processed_frame = self.process_frame(frame)

            # Natijani ko'rsatish
            cv2.imshow('Iron Man Holographic Interface', processed_frame)

            # Klaviatura inputini tekshirish
            key = cv2.waitKey(1) & 0xFF

            # 'Q' yoki 'ESC' tugmasi bosilsa - chiqish
            if key == ord('q') or key == ord('Q') or key == 27:
                print("\n👋 Dastur to'xtatilmoqda...")
                self.is_running = False

            # 'R' tugmasi - obyektlarni reset qilish
            elif key == ord('r') or key == ord('R'):
                print("🔄 Obyektlar qayta yuklanmoqda...")
                self.object_manager = ObjectManager(self.frame_width, self.frame_height)

            # 'D' tugmasi - debug mode
            elif key == ord('d') or key == ord('D'):
                global DEBUG_MODE
                DEBUG_MODE = not DEBUG_MODE
                print(f"🔧 Debug mode: {'ON' if DEBUG_MODE else 'OFF'}")

    def cleanup(self):
        """Resurslarni tozalash"""
        print("🧹 Resurslar tozalanmoqda...")

        # Kamerani yopish
        self.cap.release()

        # Oynalarni yopish
        cv2.destroyAllWindows()

        # Hand Tracker'ni yopish
        self.hand_tracker.cleanup()

        print("✅ Tozalandi. Xayr!")


def main():
    """
    Dasturning kirish nuqtasi
    """
    try:
        # Interfeys obyektini yaratish
        app = IronManInterface()

        # Dasturni ishga tushirish
        app.run()

    except KeyboardInterrupt:
        print("\n\n⚠️ Dastur foydalanuvchi tomonidan to'xtatildi (Ctrl+C)")

    except Exception as e:
        print(f"\n❌ XATO yuz berdi: {e}")
        import traceback
        traceback.print_exc()

    finally:
        # Resurslarni har qanday holatda tozalash
        if 'app' in locals():
            app.cleanup()


if __name__ == "__main__":
    """
    Faqat to'g'ridan-to'g'ri ishga tushirilganda ishlaydi
    """
    print("""
    ╔═══════════════════════════════════════════════════════════════╗
    ║                                                               ║
    ║   ██╗██████╗  ██████╗ ███╗   ██╗    ███╗   ███╗ █████╗ ███╗  ║
    ║   ██║██╔══██╗██╔═══██╗████╗  ██║    ████╗ ████║██╔══██╗████╗ ║
    ║   ██║██████╔╝██║   ██║██╔██╗ ██║    ██╔████╔██║███████║██╔██╗║
    ║   ██║██╔══██╗██║   ██║██║╚██╗██║    ██║╚██╔╝██║██╔══██║██║╚██║
    ║   ██║██║  ██║╚██████╔╝██║ ╚████║    ██║ ╚═╝ ██║██║  ██║██║ ╚█║
    ║   ╚═╝╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝    ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚╝
    ║                                                               ║
    ║           HOLOGRAPHIC GESTURE INTERFACE v1.0                 ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)

    main()
