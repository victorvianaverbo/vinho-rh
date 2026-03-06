import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_THEME_COLOR
import zipfile
from PIL import Image

PPTX_PATH = "F:/Downloads/BackUp Vinho.pptx"
IMAGES_DIR = "C:/Users/Victor/Desktop/Projetos/vinho-rh/images"
os.makedirs(IMAGES_DIR, exist_ok=True)

prs = Presentation(PPTX_PATH)
print(f"Total de slides: {len(prs.slides)}")

colors_found = set()
fonts_found = set()

def extract_colors_fonts(shape):
    if hasattr(shape, 'shapes'):  # group
        for s in shape.shapes:
            extract_colors_fonts(s)
        return
    if hasattr(shape, 'fill'):
        try:
            fill = shape.fill
            if fill.type is not None:
                try:
                    colors_found.add(str(fill.fore_color.rgb))
                except:
                    pass
        except:
            pass
    if hasattr(shape, 'text_frame'):
        for para in shape.text_frame.paragraphs:
            for run in para.runs:
                try:
                    if run.font.color and run.font.color.type:
                        colors_found.add(str(run.font.color.rgb))
                except:
                    pass
                if run.font.name:
                    fonts_found.add(run.font.name)

# Extract slide content
slide_summaries = []
for i, slide in enumerate(prs.slides):
    texts = []
    for shape in slide.shapes:
        extract_colors_fonts(shape)
        if hasattr(shape, 'text_frame'):
            for para in shape.text_frame.paragraphs:
                t = para.text.strip()
                if t:
                    texts.append(t)
    slide_summaries.append((i+1, texts))

# Extract images from PPTX (it's a zip)
print("\n--- EXTRAINDO IMAGENS ---")
saved_images = []
with zipfile.ZipFile(PPTX_PATH, 'r') as z:
    media_files = [f for f in z.namelist() if f.startswith('ppt/media/')]
    print(f"Total de arquivos de mídia: {len(media_files)}")
    for mf in media_files:
        fname = os.path.basename(mf)
        ext = os.path.splitext(fname)[1].lower()
        if ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp', '.svg', '.emf', '.wmf']:
            out_path = os.path.join(IMAGES_DIR, fname)
            with z.open(mf) as src, open(out_path, 'wb') as dst:
                dst.write(src.read())
            saved_images.append(fname)
            # Get image size if possible
            if ext in ['.png', '.jpg', '.jpeg']:
                try:
                    with Image.open(out_path) as img:
                        print(f"  {fname}: {img.size[0]}x{img.size[1]} px ({img.mode})")
                except:
                    print(f"  {fname}: salvo")
            else:
                print(f"  {fname}: salvo ({ext})")

print(f"\nTotal imagens salvas: {len(saved_images)}")

# Print slide summaries
print("\n--- RESUMO DOS SLIDES ---")
for num, texts in slide_summaries:
    print(f"\nSlide {num}:")
    for t in texts[:8]:
        print(f"  {t[:120]}")

print(f"\n--- FONTES ENCONTRADAS ---")
for f in sorted(fonts_found):
    print(f"  {f}")

print(f"\n--- CORES ENCONTRADAS ---")
for c in sorted(colors_found):
    try:
        r, g, b = int(c[0:2],16), int(c[2:4],16), int(c[4:6],16)
        print(f"  #{c} → rgb({r},{g},{b})")
    except:
        print(f"  {c}")
