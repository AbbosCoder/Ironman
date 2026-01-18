# 🦾 Iron Man Holographic Interface

**Real-time Gesture-Based Computer Vision Interface** - Tony Stark uslubidagi holografik boshqaruv tizimi.

---

## 📋 Umumiy Ma'lumot

Bu loyiha Python, OpenCV va MediaPipe texnologiyalari yordamida yaratilgan ilg'or Computer Vision va Human-Computer Interaction (HCI) ilova. Foydalanuvchi qo'l va barmoq harakatlari orqali virtual obyektlarni boshqarishi mumkin.

### ✨ Asosiy Imkoniyatlar

- ✅ **Real-time qo'l kuzatuvi** - MediaPipe orqali yuqori aniqlikda
- ✅ **Pinch gesture** - ikki barmoq bilan obyektni ushlab ko'chirish
- ✅ **Zoom in/out** - barmoqlarni yoyish/qisish orqali masshtablash
- ✅ **Auto-connect** - obyektlarni bir-biriga yaqinlashtirganda avtomatik bog'lash
- ✅ **Futuristik UI** - Iron Man filmlaridagi uslubda interfeys
- ✅ **Neon effektlar** - yorug'lik, glow, pulse animatsiyalar
- ✅ **Performance optimizatsiya** - past kamera sifatida ham ishlaydi
- ✅ **Modulli arxitektura** - kelajakda AR/3D'ga oson o'tish

---

## 🏗️ Arxitektura

```
Ironman/
│
├── main.py              # Asosiy dastur (Main Loop)
├── hand_tracking.py     # Qo'l kuzatuvi (MediaPipe)
├── objects.py           # Virtual obyektlar (Dragging, Scaling, Connections)
├── ui_renderer.py       # Futuristik UI (HUD, Panels, Effects)
├── config.py            # Barcha sozlamalar
├── requirements.txt     # Kerakli kutubxonalar
└── README.md            # Qo'llanma (siz o'qiyapsiz)
```

### Modullar Vazifasi

| Modul | Vazifasi |
|-------|----------|
| `main.py` | Dasturning asosiy sikli, barcha modullarni birlashtiradi |
| `hand_tracking.py` | MediaPipe orqali qo'l va barmoqlarni kuzatish |
| `objects.py` | Virtual obyektlarni yaratish, boshqarish, bog'lash |
| `ui_renderer.py` | Iron Man uslubidagi interfeys va vizual effektlar |
| `config.py` | Barcha parametrlar bir joyda (oson sozlash) |

---

## 🚀 Ishga Tushirish

### 1. Tizim Talablari

- **Python**: 3.8 yoki yuqori
- **Kamera**: Istalgan USB/Built-in kamera
- **OS**: Windows, macOS, Linux

### 2. O'rnatish

#### a) Loyihani yuklab olish

```bash
cd E:\Ironman
```

#### b) Virtual muhit yaratish (tavsiya etiladi)

```bash
python -m venv venv
```

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

#### c) Kerakli kutubxonalarni o'rnatish

```bash
pip install -r requirements.txt
```

**Yoki qo'lda:**

```bash
pip install opencv-python mediapipe numpy
```

### 3. Ishga Tushirish

```bash
python main.py
```

### 4. To'xtatish

- **Q** tugmasini bosing
- Yoki **ESC** tugmasini bosing
- Yoki **Ctrl+C** (terminal)

---

## 🎮 Qanday Foydalanish

### Gesture'lar (Qo'l Harakatlari)

| Harakat | Ta'rif | Natija |
|---------|--------|--------|
| **Pinch** | Bosh barmoq + ko'rsatkich barmoqni yaqinlashtiring | Obyektni tanlash |
| **Pinch + Drag** | Pinch holatda qo'lni suring | Obyektni ko'chirish |
| **Pinch + Spread** | Pinch holatda barmoqlarni yoying | Zoom In (kattalashtirish) |
| **Pinch + Squeeze** | Pinch holatda barmoqlarni qising | Zoom Out (kichraytirish) |
| **Drag Near** | Obyektni boshqasiga yaqinlashtiring | Avtomatik bog'lanish |

### Klaviatura Tugmalari

| Tugma | Vazifasi |
|-------|----------|
| **Q** yoki **ESC** | Dasturdan chiqish |
| **R** | Obyektlarni qayta yuklash (reset) |
| **D** | Debug rejimini yoqish/o'chirish |

---

## ⚙️ Sozlash (config.py)

`config.py` faylida barcha parametrlarni o'zgartirishingiz mumkin:

### Kamera Sozlamalari

```python
CAMERA_WIDTH = 1280      # Kadr kengligi
CAMERA_HEIGHT = 720      # Kadr balandligi
CAMERA_FPS = 30          # Kadrlar soni (soniyada)
```

### Gesture Sozlamalari

```python
PINCH_THRESHOLD = 40           # Pinch uchun maksimal masofa (piksel)
ZOOM_SENSITIVITY = 1.5         # Zoom sezgirligi
CONNECT_THRESHOLD = 80         # Bog'lanish masofasi
```

### Vizual Effektlar

```python
COLOR_CYAN = (255, 255, 0)     # Neon ranglar
GLOW_BLUR_SIZE = 15            # Glow effekt o'lchami
PULSE_SPEED = 0.1              # Pulse animatsiya tezligi
```

### Performance

```python
SHOW_FPS = True                # FPS ko'rsatish
DEBUG_MODE = False             # Debug rejimi
MIN_DETECTION_CONFIDENCE = 0.5 # Aniqlash ishonchi (past kamera uchun kamaytiring)
```

---

## 🎨 Vizual Elementlar

### Ranglar (Neon Palitra)

- **Cyan (Moviy-Yashil)**: Asosiy interfeys
- **Magenta (Pushti)**: Status paneli va zoom out
- **Yellow (Sariq)**: Pinch chiziqlar va bog'lanishlar
- **Green (Yashil)**: Zoom in va active holatlar
- **Purple (Binafsha)**: Obyektlar
- **Blue (Ko'k)**: Barmoq markerlar

### UI Elementlari

1. **Header Panel** - Yuqorida, dastur nomi
2. **Instructions Panel** - Chapda, gesture ko'rsatmalari
3. **Status Panel** - O'ngda, real-time holat
4. **FPS Counter** - Pastda, performance ko'rsatkichi
5. **Glow Effects** - Obyekt tanlanganda yorug'lik
6. **Pulse Animation** - Ob'ektlar "nafas olayotgandek" animatsiya
7. **Connection Lines** - Bog'langan obyektlar orasida animatsiyali chiziqlar

---

## 🔧 Muammolarni Hal Qilish

### Kamera ochilmayapti

```
❌ XATO: Kamera ochilmadi!
```

**Yechim:**
1. Kamera ulangan va ishlab turganini tekshiring
2. Boshqa dasturlar (Zoom, Skype) kamerani ishlatmayotganini tekshiring
3. Kamera drayverlarini yangilang
4. Boshqa kamera indexini sinab ko'ring (`cv2.VideoCapture(1)` yoki `(2)`)

### Qo'l aniqlanmayapti

**Yechim:**
1. Yaxshi yoritilgan joyda ishlang
2. Qo'lingizni kameraga yaqinroq qiling
3. `config.py`da `MIN_DETECTION_CONFIDENCE`ni kamaytiring (0.3 ga)

### Dastur sekin ishlayapti (past FPS)

**Yechim:**
1. Kamera resolutionni kamaytiring: `CAMERA_WIDTH = 640`, `CAMERA_HEIGHT = 480`
2. `MAX_NUM_HANDS = 1` qiling (faqat bitta qo'l)
3. Boshqa dasturlarni yoping

### Pinch juda sezgir yoki kam sezgir

**Yechim:**
- `PINCH_THRESHOLD`ni sozlang:
  - Kattalashtiring (50-60) - kam sezgir
  - Kichraytiring (30-35) - ko'proq sezgir

### Zoom ishlayapti lekin juda tez

**Yechim:**
- `ZOOM_SENSITIVITY`ni oshiring (2.0 yoki 3.0)

---

## 🚧 Kelajakdagi Rivojlanish Yo'nalishlari

### Qisqa Muddatli (v1.1 - v1.5)

- [ ] Bir nechta qo'l bilan ishlash
- [ ] Ko'proq gesture'lar (rotate, flick, swipe)
- [ ] Ovoz effektlari (Iron Man jarvis uslubida)
- [ ] Obyekt turlari (text, image, video)
- [ ] Saqlash/Yuklash funksiyasi (obyektlar holatini)

### O'rta Muddatli (v2.0)

- [ ] 3D obyektlar (OpenGL yoki PyQt3D)
- [ ] Multi-touch (ikki qo'l bir vaqtda)
- [ ] Gesture recording/playback
- [ ] Machine learning orqali custom gesture'lar
- [ ] Web interfeys (WebRTC orqali)

### Uzoq Muddatli (v3.0+)

- [ ] Augmented Reality (AR) integratsiya
- [ ] VR qurilmalari bilan ishlash
- [ ] Haqiqiy holografik displeylar (Looking Glass)
- [ ] AI yordamchi (voice commands + gestures)
- [ ] Multi-user collaboration

---

## 📚 Qo'shimcha Resurslar

### Texnologiyalar

- **OpenCV**: https://opencv.org/
- **MediaPipe**: https://google.github.io/mediapipe/
- **NumPy**: https://numpy.org/

### O'qish Uchun

- [MediaPipe Hands Documentation](https://google.github.io/mediapipe/solutions/hands.html)
- [OpenCV Python Tutorials](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html)
- [Gesture Recognition Research Papers](https://scholar.google.com/scholar?q=hand+gesture+recognition)

### Inspiratsiya

- Iron Man (MCU Films) - Holographic UI
- Minority Report - Gesture Interface
- HoloLens - Mixed Reality

---

## 👨‍💻 Ishlab Chiquvchi

**Expert Python Computer Vision Engineer**

Ushbu loyiha professional darajada, to'liq izohlar bilan yozilgan va kelajakda rivojlantirish uchun tayyor.

---

## 📄 Litsenziya

Bu loyiha ta'lim maqsadida yaratilgan. Erkin foydalanishingiz mumkin.

---

## 🙏 Minnatdorchilik

- Google MediaPipe jamoasiga
- OpenCV hamjamiyatiga
- Iron Man filmlariga (inspiratsiya uchun)

---

**🎬 "I am Iron Man" - Tony Stark**

Omad! Savollar bo'lsa, Issues bo'limida yozing.
