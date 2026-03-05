import qrcode

link = input("Enter link to convert into QR: ").strip()
img = qrcode.make(link)
img.save("qrcode.png")
print("✅ QR code saved as qrcode.png")


# Run py generate_qr.py