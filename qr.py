import qrcode
from io import BytesIO
from aiogram.types import BufferedInputFile

def generate_qr(text: str) -> BufferedInputFile:
    qr = qrcode.make(text)
    bio = BytesIO()
    qr.save(bio, format="PNG")
    bio.seek(0)
    return BufferedInputFile(bio.getvalue(), filename="payment_qr.png")
