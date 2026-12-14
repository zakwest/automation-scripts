from PIL import ImageGrab
img = ImageGrab.grab()
img.save("screenshot.png")
print("Saved screenshot")
