import cv2
from pyzbar.pyzbar import decode
import webbrowser
import time
from urllib.parse import urlparse, parse_qs, quote

cap = cv2.VideoCapture(0)

print("📷 Smart All-in-One Scanner Started")
print("Press Q to Quit")

last_scanned_time = 0
cooldown = 3

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    codes = decode(gray)

    for code in codes:
        x, y, w, h = code.rect

        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        data = code.data.decode("utf-8")
        code_type = code.type

        cv2.putText(frame, f"{code_type}: {data}", (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        current_time = time.time()
        if current_time - last_scanned_time < cooldown:
            continue

        print("\n🔍 Detected:", data)

        # 1️⃣ 💰 UPI QR (Google Pay)
        if data.startswith("upi://"):
            print("💰 Opening Google Pay...")
            webbrowser.open(data)

        # 2️⃣ 🌐 Website
        elif data.startswith("http"):
            print("🌐 Opening Website...")
            webbrowser.open(data)

        # 3️⃣ 📍 Location (Google Maps QR)
        elif "maps.google.com" in data or "goo.gl/maps" in data:
            print("📍 Opening Location...")
            webbrowser.open(data)

        # 4️⃣ 📚 Book Barcode (ISBN - 10 or 13 digits)
        elif data.isdigit() and len(data) in [10, 13]:
            print("📚 Book Barcode Detected")
            book_url = f"https://www.google.com/search?q=ISBN+{data}"
            webbrowser.open(book_url)

        # 5️⃣ 📦 Normal Barcode
        elif data.isdigit():
            print("📦 Product Barcode Detected")
            product_url = f"https://www.google.com/search?q=product+barcode+{data}"
            webbrowser.open(product_url)

        else:
            print("⚠️ Unknown Code → Searching Google")
            search_url = f"https://www.google.com/search?q={quote(data)}"
            webbrowser.open(search_url)

        last_scanned_time = current_time

    cv2.imshow("📱 Smart Scanner", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
