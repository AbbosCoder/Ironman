# ⚡ Tezkor Ishga Tushirish Qo'llanmasi

## 1️⃣ Birinchi Marta (5 daqiqa)

### Windows uchun:

```bash
# 1. Terminalda loyiha papkasiga o'ting
cd E:\Ironman

# 2. Virtual muhit yarating
python -m venv venv

# 3. Virtual muhitni faollashtiring
venv\Scripts\activate

# 4. Kutubxonalarni o'rnating
pip install -r requirements.txt

# 5. Dasturni ishga tushiring
python main.py
```

### macOS/Linux uchun:

```bash
# 1. Terminalda loyiha papkasiga o'ting
cd /path/to/Ironman

# 2. Virtual muhit yarating
python3 -m venv venv

# 3. Virtual muhitni faollashtiring
source venv/bin/activate

# 4. Kutubxonalarni o'rnating
pip install -r requirements.txt

# 5. Dasturni ishga tushiring
python main.py
```

---

## 2️⃣ Keyingi Safar (10 soniya)

```bash
# 1. Virtual muhitni faollashtiring
# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate

# 2. Dasturni ishga tushiring
python main.py
```

---

## 3️⃣ Birinchi Sinov (1 daqiqa)

Dastur ishga tushgandan keyin:

1. ✋ **Qo'lingizni kameraga ko'rsating**
   - Qo'lingiz yashil skeleton bilan ko'rinadi

2. 🤏 **Pinch qiling** (bosh barmoq + ko'rsatkich barmoq)
   - Ikki barmoqni bir-biriga yaqinlashtiring

3. 🎯 **Obyektni tanlang**
   - Pinch holatda obyektga bosing
   - Obyekt yorqiroq bo'lib, pulse qiladi

4. 🖱️ **Sudrang**
   - Pinch holatda qo'lingizni suring
   - Obyekt qo'lingiz bilan birga harakat qiladi

5. 🔍 **Zoom qiling**
   - Pinch holatda barmoqlarni yoying (Zoom In)
   - Pinch holatda barmoqlarni qising (Zoom Out)

6. 🔗 **Bog'lang**
   - Bitta obyektni boshqasiga yaqinlashtiring
   - Ular avtomatik bog'lanadi (sariq chiziq paydo bo'ladi)

7. ❌ **Chiqing**
   - **Q** yoki **ESC** tugmasini bosing

---

## 4️⃣ Muammolar?

### ❌ "pip: command not found"

```bash
# Python to'g'ri o'rnatilganini tekshiring
python --version

# pip ni alohida o'rnating (Windows)
python -m ensurepip --upgrade

# pip ni alohida o'rnating (macOS/Linux)
python3 -m ensurepip --upgrade
```

### ❌ "Kamera ochilmadi"

1. Kamera boshqa dasturda ishlatilmayotganini tekshiring
2. Kamera ruxsatlarini tekshiring (Settings → Privacy)
3. USB kamera bo'lsa, qayta ulanib ko'ring

### ❌ "ModuleNotFoundError"

```bash
# Virtual muhit faollashtirilganini tekshiring
# Terminal boshida (venv) ko'rinishi kerak

# Qayta o'rnatib ko'ring
pip install --upgrade -r requirements.txt
```

### ❌ Qo'l aniqlanmayapti

1. Yoritilgan joyda ishlang
2. Qo'lingizni kameraga yaqinroq qiling
3. `config.py`da bu qatorni o'zgartiring:
   ```python
   MIN_DETECTION_CONFIDENCE = 0.3  # (0.5 o'rniga)
   ```

### ❌ Dastur sekin ishlayapti

`config.py`da:

```python
CAMERA_WIDTH = 640   # 1280 o'rniga
CAMERA_HEIGHT = 480  # 720 o'rniga
MAX_NUM_HANDS = 1    # 2 o'rniga
```

---

## 5️⃣ Foydali Maslahatlar

### 💡 Eng Yaxshi Natija Uchun

- ✅ Yaxshi yoritilgan joy
- ✅ Oddiy fon (devor yoki parda)
- ✅ Qo'lingiz kameraga to'liq ko'rinsin
- ✅ Kameradan 50-100 sm masofada

### 💡 Gesture'larni Yaxshiroq Bajarish

- **Pinch**: Barmoqlarni to'liq yaqinlashtiring (1-2 cm gacha)
- **Zoom**: Sekin va silliq harakat qiling
- **Drag**: Pinch holatini ushlab turing

### 💡 Performance Oshirish

- Kamera resolutionni kamaytiring
- Boshqa dasturlarni yoping
- Faqat bitta qo'l ishlatib ko'ring

---

## 6️⃣ Keyingi Qadamlar

✅ Dastur ishga tushdi? Ajoyib!

Endi:

1. 📖 **README.md**ni o'qing - to'liq qo'llanma
2. 🎨 **config.py**ni sozlang - o'z ta'mingizga moslashtiring
3. 🚀 **Kengaytiring** - o'z gesture'laringizni qo'shing

---

**Omad! Savollar bo'lsa, README.md'ga qarang yoki Issues yarating.**

🦾 **"Sometimes you gotta run before you can walk."** - Tony Stark
