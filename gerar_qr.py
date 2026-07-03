import qrcode

uri = "otpauth://totp/SistemaOS:edson@email.com?secret=4ODZYUWSIJJ4XRCL7TV56K52FSHLBO5M&issuer=SistemaOS"

img = qrcode.make(uri)

img.save("mfa.png")

print("QR Code gerado!")