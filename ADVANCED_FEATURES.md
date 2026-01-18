# 🚀 Ilg'or Imkoniyatlar va Kengaytirish

## 🎯 Hozirgi Arxitektura Afzalliklari

Ushbu loyiha kelajakda quyidagi yo'nalishlarda rivojlanishi uchun maxsus arxitektura bilan yozilgan:

### ✅ Modulli Tuzilma

```
HandTracker → GestureRecognizer → ObjectManager → UIRenderer
```

Har bir modul mustaqil va almashtirish mumkin.

### ✅ Abstraktsiya Qatlamlari

- **Input Layer**: `HandTracker` (kamera → qo'l ma'lumotlari)
- **Processing Layer**: Gesture recognition logika
- **Business Layer**: `ObjectManager` (obyektlar holati)
- **Presentation Layer**: `FuturisticUI` (vizualizatsiya)

Bu arxitektura:
- 3D obyektlarga o'tishni osonlashtiradi (faqat UI layer'ni almashtirish)
- AR/VR integratsiyasini mumkin qiladi
- Web versiya yasashga yordam beradi (WebRTC orqali)

---

## 🔧 Custom Gesture Yaratish

### 1. Yangi Gesture Qo'shish

`hand_tracking.py`ga yangi funksiya qo'shing:

```python
def detect_swipe(self, current_pos, previous_pos, threshold=100):
    """
    Swipe gesture (chapga/o'ngga surish)

    Args:
        current_pos: Hozirgi pozitsiya
        previous_pos: Avvalgi pozitsiya
        threshold: Minimal masofa

    Returns:
        'swipe_left', 'swipe_right', yoki None
    """
    if previous_pos is None:
        return None

    dx = current_pos[0] - previous_pos[0]

    if abs(dx) < threshold:
        return None

    return 'swipe_right' if dx > 0 else 'swipe_left'
```

### 2. Gesture'ni Main Loop'ga Integratsiya

`main.py`da:

```python
# previous_pos'ni saqlash
self.previous_hand_pos = None

# process_frame() ichida:
if fingers_data:
    current_pos = fingers_data[0]['index']

    swipe_gesture = self.hand_tracker.detect_swipe(
        current_pos,
        self.previous_hand_pos
    )

    if swipe_gesture == 'swipe_right':
        self._on_swipe_right()

    self.previous_hand_pos = current_pos
```

### 3. Action Handler Yaratish

```python
def _on_swipe_right(self):
    """Swipe right gesture handler"""
    # Keyingi obyektni tanlash
    current_obj = self.object_manager.get_selected_object()
    next_obj = self.object_manager.get_next_object(current_obj)
    self.object_manager.select_object(next_obj)
```

---

## 🎨 Yangi Obyekt Turi Qo'shish

### 1. Obyekt Klassini Kengaytirish

`objects.py`da:

```python
class VirtualObject:
    # Mavjud turlar
    CIRCLE = 'circle'
    SQUARE = 'square'

    # Yangi tur
    STAR = 'star'

    def _draw_star(self, frame, size):
        """Yulduz shakli chizish"""
        points = []
        for i in range(10):
            angle = math.radians(36 * i)
            radius = size if i % 2 == 0 else size / 2
            px = int(self.x + radius * math.cos(angle - math.pi/2))
            py = int(self.y + radius * math.sin(angle - math.pi/2))
            points.append([px, py])

        points = np.array(points, np.int32)
        cv2.fillPoly(frame, [points], self.color)
        cv2.polylines(frame, [points], True, COLOR_CYAN, 2)

    def draw(self, frame):
        # Mavjud kodga qo'shish
        elif self.obj_type == self.STAR:
            self._draw_star(overlay, pulse_size)
```

### 2. Yangi Obyekt Yaratish

```python
star_obj = VirtualObject(
    obj_id=10,
    x=400,
    y=300,
    obj_type=VirtualObject.STAR,
    color=COLOR_YELLOW
)
```

---

## 🌐 3D Obyektlar (OpenGL)

### 1. PyOpenGL O'rnatish

```bash
pip install PyOpenGL PyOpenGL_accelerate
```

### 2. 3D Obyekt Klassi

Yangi fayl: `objects_3d.py`

```python
from OpenGL.GL import *
from OpenGL.GLU import *
import pygame

class VirtualObject3D:
    """3D obyekt"""

    def __init__(self, x, y, z):
        self.x, self.y, self.z = x, y, z
        self.rotation = [0, 0, 0]

    def rotate(self, rx, ry, rz):
        """Obyektni aylantirish"""
        self.rotation[0] += rx
        self.rotation[1] += ry
        self.rotation[2] += rz

    def draw(self):
        """3D obyektni chizish"""
        glPushMatrix()
        glTranslatef(self.x, self.y, self.z)
        glRotatef(self.rotation[0], 1, 0, 0)
        glRotatef(self.rotation[1], 0, 1, 0)
        glRotatef(self.rotation[2], 0, 0, 1)

        # Kub chizish
        glutSolidCube(1.0)

        glPopMatrix()
```

### 3. Gesture bilan 3D Rotation

```python
# Two-finger rotation
def detect_rotation_gesture(self, thumb_pos, index_pos, prev_positions):
    """
    Ikki barmoq bilan aylanish
    """
    # Burchakni hisoblash
    angle = math.atan2(
        index_pos[1] - thumb_pos[1],
        index_pos[0] - thumb_pos[0]
    )

    # Avvalgi burchak bilan solishtirish
    if prev_positions:
        prev_angle = prev_positions['angle']
        rotation_delta = angle - prev_angle
        return rotation_delta

    return 0
```

---

## 🔊 Ovoz Effektlari

### 1. PyGame O'rnatish

```bash
pip install pygame
```

### 2. Sound Manager

Yangi fayl: `sound_manager.py`

```python
import pygame

class SoundManager:
    """Ovoz effektlari menejeri"""

    def __init__(self):
        pygame.mixer.init()
        self.sounds = {
            'pinch': pygame.mixer.Sound('sounds/pinch.wav'),
            'zoom_in': pygame.mixer.Sound('sounds/zoom_in.wav'),
            'zoom_out': pygame.mixer.Sound('sounds/zoom_out.wav'),
            'connect': pygame.mixer.Sound('sounds/connect.wav'),
        }

    def play(self, sound_name):
        """Ovozni ijro etish"""
        if sound_name in self.sounds:
            self.sounds[sound_name].play()
```

### 3. Main Loop'ga Integratsiya

```python
# main.py
self.sound_manager = SoundManager()

# Pinch hodisasida
def _on_pinch_start(self, position):
    self.sound_manager.play('pinch')
    # ...
```

---

## 🤖 Machine Learning Integratsiya

### 1. Custom Gesture ML Model

```python
from sklearn.ensemble import RandomForestClassifier
import numpy as np

class GestureMLRecognizer:
    """ML bilan gesture aniqlash"""

    def __init__(self):
        self.model = RandomForestClassifier()
        self.is_trained = False

    def extract_features(self, hand_landmarks):
        """Xususiyatlarni ajratib olish"""
        features = []

        # Barcha landmark'lardan masofa, burchak, nisbatlar
        for i in range(21):
            landmark = hand_landmarks.landmark[i]
            features.extend([landmark.x, landmark.y, landmark.z])

        return np.array(features)

    def train(self, X_train, y_train):
        """Modelni o'rgatish"""
        self.model.fit(X_train, y_train)
        self.is_trained = True

    def predict(self, hand_landmarks):
        """Gesture'ni bashorat qilish"""
        if not self.is_trained:
            return None

        features = self.extract_features(hand_landmarks)
        prediction = self.model.predict([features])

        return prediction[0]
```

### 2. Gesture Recording

```python
class GestureRecorder:
    """Gesture'larni yozib olish (training uchun)"""

    def __init__(self):
        self.recordings = []
        self.is_recording = False
        self.current_label = None

    def start_recording(self, label):
        """Yozishni boshlash"""
        self.is_recording = True
        self.current_label = label

    def add_frame(self, hand_landmarks):
        """Kadr qo'shish"""
        if self.is_recording:
            features = extract_features(hand_landmarks)
            self.recordings.append({
                'features': features,
                'label': self.current_label
            })

    def stop_recording(self):
        """Yozishni to'xtatish"""
        self.is_recording = False

    def export_training_data(self):
        """Training data'ni eksport qilish"""
        X = [r['features'] for r in self.recordings]
        y = [r['label'] for r in self.recordings]
        return X, y
```

---

## 🌍 Web Versiya (WebRTC)

### Backend (Flask + SocketIO)

```python
from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import cv2
import base64

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

@socketio.on('video_frame')
def handle_video_frame(data):
    """Client'dan video kadr qabul qilish"""
    # Base64'dan decode
    frame_data = base64.b64decode(data['frame'])

    # Process frame (hand tracking, gesture recognition)
    # ...

    # Natijani qaytarish
    emit('gesture_data', {
        'gestures': processed_gestures,
        'objects': object_states
    })
```

### Frontend (JavaScript)

```javascript
// WebRTC orqali kamera
const video = document.getElementById('video');
const canvas = document.getElementById('canvas');
const socket = io('http://localhost:5000');

navigator.mediaDevices.getUserMedia({ video: true })
    .then(stream => {
        video.srcObject = stream;

        // Kadrlarni yuborish
        setInterval(() => {
            canvas.getContext('2d').drawImage(video, 0, 0);
            const frame = canvas.toDataURL('image/jpeg');

            socket.emit('video_frame', { frame: frame });
        }, 33); // ~30 FPS
    });

// Gesture natijalarini qabul qilish
socket.on('gesture_data', (data) => {
    updateUI(data.gestures, data.objects);
});
```

---

## 📱 Mobile Versiya (React Native)

### 1. Camera Component

```javascript
import { Camera } from 'expo-camera';

export default function GestureCamera() {
    const [hasPermission, setHasPermission] = useState(null);

    useEffect(() => {
        (async () => {
            const { status } = await Camera.requestCameraPermissionsAsync();
            setHasPermission(status === 'granted');
        })();
    }, []);

    const handleCameraStream = async () => {
        // MediaPipe Web bilan integratsiya
        // ...
    };

    return (
        <Camera
            style={styles.camera}
            onCameraReady={handleCameraStream}
        />
    );
}
```

---

## 🎮 Game Integration

### Unity C# Integratsiya

```csharp
using UnityEngine;
using System.Net.Sockets;

public class GestureController : MonoBehaviour
{
    private TcpClient client;

    void Start()
    {
        // Python server'ga ulanish
        client = new TcpClient("localhost", 5000);
    }

    void Update()
    {
        // Gesture data'ni olish
        string gestureData = ReceiveGestureData();

        // Unity obyektlarini boshqarish
        if (gestureData == "pinch")
        {
            // Obyektni tanlash
            SelectObject();
        }
        else if (gestureData == "zoom_in")
        {
            // Kattalashtirish
            transform.localScale *= 1.1f;
        }
    }
}
```

---

## 🔮 Kelajak: Holografik Displey

### Looking Glass Display Integratsiya

```python
# HoloPlay Service API
import requests

class HolographicDisplay:
    """Looking Glass holografik displey"""

    def __init__(self):
        self.api_url = "http://localhost:11222/display"

    def render_hologram(self, quilt_image):
        """Hologram'ni render qilish"""
        # Quilt formatida rasm yuborish
        response = requests.post(
            f"{self.api_url}/render",
            files={'quilt': quilt_image}
        )

        return response.json()
```

---

## 📊 Performance Monitoring

### Profiling Tool

```python
import time
import functools

def profile_function(func):
    """Funksiya ishlash vaqtini o'lchash"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()

        print(f"{func.__name__}: {(end - start) * 1000:.2f}ms")
        return result

    return wrapper

# Ishlatish
@profile_function
def process_frame(self, frame):
    # ...
```

---

## 🚀 Deployment

### Docker Container

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# System dependencies
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["python", "main.py"]
```

---

**Omad kelajakdagi rivojlantirishlarda! 🚀**
