import os

lightbox_html = """
<div class="lightbox-modal" id="lightboxModal" onclick="cerrarLightbox()">
  <span class="lightbox-cerrar">&times;</span>
  <img class="lightbox-contenido" id="lightboxImg">
  <div class="lightbox-caption" id="lightboxCaption"></div>
</div>
"""

base_dir = r"c:\Users\silva\OneDrive\Escritorio\página-vicente"

for root, dirs, files in os.walk(base_dir):
    if "index.html" in files:
        filepath = os.path.join(root, "index.html")
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        
        if "id=\"lightboxModal\"" not in content:
            # Insert before the last script tag or before </body>
            if "</body>" in content:
                content = content.replace("</body>", lightbox_html + "\n</body>")
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(content)
                print(f"Fixed {filepath}")
            else:
                print(f"Could not find </body> in {filepath}")
