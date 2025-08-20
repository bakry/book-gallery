import os
import json
import time

folder = os.path.join("galary", "image")
output_file = os.path.join("galary", "images.json")

def update_json():
    files = [f for f in os.listdir(folder) if f.lower().endswith((".jpg", ".jpeg", ".png", ".gif", ".webp"))]
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(files, f, ensure_ascii=False, indent=2)
    print("✅ تم تحديث images.json بعدد", len(files), "صورة")

previous_files = set(os.listdir(folder))

print("🔹 مراقبة مجلد الصور تلقائياً... اضغط Ctrl+C للإيقاف")

try:
    while True:
        current_files = set(os.listdir(folder))
        if current_files != previous_files:
            update_json()
            previous_files = current_files
        time.sleep(2)
except KeyboardInterrupt:
    print("\n🛑 تم إيقاف المراقبة")
