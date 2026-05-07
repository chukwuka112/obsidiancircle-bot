from PIL import Image, ImageFilter, ImageDraw, ImageFont
from io import BytesIO
from aiogram.types import BufferedInputFile

def create_blurred_image(image_path: str) -> BufferedInputFile:
    with Image.open(image_path) as img:
        blurred = img.filter(ImageFilter.GaussianBlur(radius=25))
        
        draw = ImageDraw.Draw(blurred)
        try:
            font = ImageFont.truetype("arial.ttf", 50)
        except:
            font = ImageFont.load_default()
        
        text = "🔒 PREMIUM LOCKED 🔒"
        w, h = blurred.size
        bbox = draw.textbbox((0,0), text, font=font)
        text_w = bbox[2] - bbox[0]
        position = ((w - text_w)//2, h//2 - 50)
        draw.text(position, text, fill=(255, 50, 50), font=font, stroke_width=4, stroke_fill=(0,0,0))
        
        bio = BytesIO()
        blurred.save(bio, format="PNG")
        bio.seek(0)
        return BufferedInputFile(bio.getvalue(), filename="locked.png")
