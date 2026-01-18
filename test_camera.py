"""
Kamera test skripti - kamera ishlayotganini tekshirish uchun
"""

import cv2
import sys

print("=" * 60)
print("KAMERA TEST SKRIPTI")
print("=" * 60)

print("\nKamera ochilmoqda...")

# Kamerani ochish (index 0 - default kamera)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ XATO: Kamera ochilmadi!")
    print("\nMumkin bo'lgan sabablar:")
    print("1. Kamera ulanmagan")
    print("2. Kamera boshqa dasturda ishlatilmoqda")
    print("3. Kamera drayver muammosi")
    print("\nYechim:")
    print("- Kamerani tekshiring")
    print("- Boshqa dasturlarni yoping (Zoom, Skype, etc)")
    print("- Kompyuterni qayta ishga tushiring")
    sys.exit(1)

print("✅ Kamera ochildi!")

# Kamera ma'lumotlarini olish
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = int(cap.get(cv2.CAP_PROP_FPS))

print(f"\nKamera ma'lumotlari:")
print(f"  Kengligi:  {width}px")
print(f"  Balandligi: {height}px")
print(f"  FPS:       {fps}")

print("\nKamera ochiq. Oynada video ko'rinishi kerak.")
print("Chiqish uchun 'Q' tugmasini bosing.\n")

frame_count = 0

while True:
    success, frame = cap.read()

    if not success:
        print("⚠️ Kadr o'qilmadi!")
        break

    # Kadr raqamini ko'rsatish
    frame_count += 1
    cv2.putText(frame, f"Frame: {frame_count}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.putText(frame, "Press 'Q' to quit", (10, height - 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

    # Oynada ko'rsatish
    cv2.imshow('Camera Test', frame)

    # 'Q' bosilsa chiqish
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

print("\n✅ Test muvaffaqiyatli yakunlandi!")
print("Kamera to'g'ri ishlayapti. Asosiy dasturni ishga tushirishingiz mumkin.\n")

# Tozalash
cap.release()
cv2.destroyAllWindows()
