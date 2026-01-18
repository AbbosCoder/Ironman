"""
Konfiguratsiya fayli - barcha sozlamalar bir joyda
"""

# ===== KAMERA SOZLAMALARI =====
CAMERA_WIDTH = 1280
CAMERA_HEIGHT = 720
CAMERA_FPS = 30

# ===== MEDIAPIPE SOZLAMALARI =====
# Qo'l aniqlash uchun minimal confidence (past kamera uchun pasaytirilgan)
MIN_DETECTION_CONFIDENCE = 0.5
MIN_TRACKING_CONFIDENCE = 0.5
MAX_NUM_HANDS = 2  # Maksimal qo'llar soni

# ===== GESTURE SOZLAMALARI =====
# Pinch (ikki barmoq yaqinlashuvi) uchun maksimal masofa (piksel)
PINCH_THRESHOLD = 40  # Bu qiymat sozlanishi mumkin
# Zoom gesture uchun minimal masofa farqi
ZOOM_SENSITIVITY = 1.5
# Obyektlarni birlashtirish uchun maksimal masofa
CONNECT_THRESHOLD = 80

# ===== OBYEKT SOZLAMALARI =====
# Boshlang'ich obyektlar soni
INITIAL_OBJECT_COUNT = 4
# Obyekt minimal va maksimal o'lchamlari
MIN_OBJECT_SIZE = 30
MAX_OBJECT_SIZE = 150
DEFAULT_OBJECT_SIZE = 60

# ===== VIZUAL EFFEKTLAR =====
# Neon ranglar (BGR formatda - OpenCV standart)
COLOR_CYAN = (255, 255, 0)      # Moviy-yashil
COLOR_MAGENTA = (255, 0, 255)   # Pushti
COLOR_YELLOW = (0, 255, 255)    # Sariq
COLOR_BLUE = (255, 100, 0)      # Ko'k
COLOR_GREEN = (0, 255, 100)     # Yashil
COLOR_PURPLE = (255, 0, 127)    # Binafsha

# Glow effekt parametrlari
GLOW_BLUR_SIZE = 15  # Blur o'lchami (toq son bo'lishi kerak)
GLOW_INTENSITY = 0.6 # Glow yorqinligi (0.0 - 1.0)

# Animatsiya parametrlari
PULSE_SPEED = 0.1  # Pulse animatsiya tezligi
CONNECTION_LINE_WIDTH = 3

# ===== UI ELEMENTLARI =====
# Panel shaffofligi
PANEL_ALPHA = 0.3
# Font sozlamalari
FONT_SCALE = 0.6
FONT_THICKNESS = 2
FONT_COLOR = COLOR_CYAN

# ===== PERFORMANCE =====
# FPS ko'rsatish
SHOW_FPS = True
# Debug rejimi
DEBUG_MODE = False
