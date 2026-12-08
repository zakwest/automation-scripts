from PIL import Image
import os
for f in os.listdir("input"):
    if f.endswith(".jpg"):
        img = Image.open(f"input/{f}")
        img.resize((800, 600)).save(f"output/{f}")
