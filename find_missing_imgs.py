import os
import re

html_files = []
for root, dirs, files in os.walk('.'):
    for f in files:
        if f.endswith('.html'):
            html_files.append(os.path.join(root, f))

all_imgs = set()
for f in html_files:
    content = open(f, encoding='utf-8').read()
    # Match strings like img/fauna/guanaco.png or ../img/flora/chilco.png
    matches = re.findall(r'<img[^>]+src=[\'"](?:\.\./)*(img/[^\'"]+)[\'"]', content)
    all_imgs.update(matches)

existing_imgs = set()
for root, dirs, files in os.walk('img'):
    for f in files:
        if f.endswith(('.png', '.jpg', '.jpeg', '.svg', '.webp')):
            path = os.path.join(root, f).replace('\\', '/')
            existing_imgs.add(path)

missing = sorted(list(all_imgs - existing_imgs))
print("Missing images:")
for m in missing:
    print(m)

print("\nExisting images count:", len(existing_imgs))
