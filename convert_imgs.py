import os
from PIL import Image

imgs = [
    (r"C:\Users\silva\.gemini\antigravity-ide\brain\40f19daf-7fe5-4857-bad3-176f02543f2e\chingue_1789349187726.jpg", "img/fauna/chingue.png"),
    (r"C:\Users\silva\.gemini\antigravity-ide\brain\40f19daf-7fe5-4857-bad3-176f02543f2e\coipo_1789349197856.jpg", "img/fauna/coipo.png"),
    (r"C:\Users\silva\.gemini\antigravity-ide\brain\40f19daf-7fe5-4857-bad3-176f02543f2e\gato_colocolo_1789349209802.jpg", "img/fauna/gato-colocolo.png"),
    (r"C:\Users\silva\.gemini\antigravity-ide\brain\40f19daf-7fe5-4857-bad3-176f02543f2e\guanaco_1789349226575.jpg", "img/fauna/guanaco.png")
]

for src, dst in imgs:
    img = Image.open(src)
    # The generated images are 1024x1024, let's resize them to 512x512 to save space and load faster on the website
    img = img.resize((512, 512), Image.Resampling.LANCZOS)
    img.save(dst)
    print("Saved", dst)
