# make_images.py
import os
from PIL import Image, ImageDraw

os.makedirs("img", exist_ok=True)


def create_token(filename, fill_color, outline_color):
    size = 80
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    margin = 6
    draw.ellipse(
        [margin, margin, size - margin, size - margin],
        fill=fill_color,
        outline=outline_color,
        width=4,
    )
    img.save(os.path.join("img", filename))


if __name__ == "__main__":
    create_token("red.png", "#E53935", "#B71C1C")
    create_token("yellow.png", "#FDD835", "#F57F17")
    print("Created img/red.png and img/yellow.png successfully.")
