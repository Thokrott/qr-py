#!/usr/bin/env python3
import qrcode
import os

import qrcode
import os

link = input("Link: ")
name = input("File name: ")

qr = qrcode.QRCode()
qr.add_data(link)
qr.make(fit=True)

qr.print_ascii(invert=True)

os.makedirs("/hdd/pfiles/qrcodes", exist_ok=True)
qr.make_image().save(f"/hdd/pfiles/qrcodes/{name}.png")

print(f"Saved: /hdd/pfiles/qrcodes/{name}.png")
