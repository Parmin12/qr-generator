import qrcode
import sys

def generate_qr(text, filename="qrcode.png"):
    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=4
    )
    qr.add_data(text)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)
    print(f"✅ QR code saved as {filename}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py 'Your text here' [filename.png]")
    else:
        text = sys.argv[1]
        filename = sys.argv[2] if len(sys.argv) > 2 else "qrcode.png"
        generate_qr(text, filename)
