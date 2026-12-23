import qrcode, barcode
from barcode.writer import ImageWriter
from pyzbar.pyzbar import decode
from PIL import Image

qrcode.make("Raisa Abedin").save("qr.png")
barcode.get("code128", "523001", writer=ImageWriter()).save("bar")
for f in ["qr.png", "bar.png"]:
    print(decode(Image.open(f))[0].data.decode())
