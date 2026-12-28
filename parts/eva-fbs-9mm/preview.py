"""Render the current public build. Usage: preview.py BUILD preview.png (Pillow >= 10.1)."""
from pathlib import Path
import sys
import trimesh
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from render import view

YEL = (242/255, 196/255, 13/255)  # SolidCraft #f2c40d

build = Path(sys.argv[1])
bg = (247, 248, 249)
sheet = Image.new('RGB', (1440, 562), (29, 34, 41))
draw = ImageDraw.Draw(sheet)


def label(x, y, text, size, color):
    draw.text((x, y), text, font=ImageFont.load_default(size=size), fill=color)


def tile(index, title, note, items, angle):
    x = 14 + (index % 3)*476
    y = 94 + (index // 3)*456
    img = Image.fromarray(view(items, *angle, px=830, bg=bg))
    draw.rectangle([x, y, x+459, y+439], fill=bg)
    sheet.paste(img.resize((365, 365), Image.Resampling.LANCZOS), (x+47, y+62))
    label(x+18, y+12, title, 22, (31, 36, 42))
    label(x+18, y+39, note, 17, (76, 85, 94))


def part(name, color, shift=(0, 0, 0)):
    return trimesh.load(build / f'{name}.stl').apply_translation(shift), color


label(28, 24, 'KEVIN   /   EVA 3', 35, '#ffcf19')
label(376, 32, 'FBS 1.1     /     9 mm X belt', 24, 'white')
plate = part('assembled-backplate', YEL)
tile(0, 'Duct side', '44 mm body and both FBS air passages',
     [plate], (-18, -58))
tile(1, 'Belt side', 'Fixed GT2 end and lower return passage',
     [plate], (13, 54))
tile(2, 'Cable covers', 'Relieved around the wider belt section',
     [plate, part('assembled-panel-left', YEL, (-18, 0, 0)),
      part('assembled-panel-right', YEL, (18, 0, 0))], (20, -70))
sheet.save(sys.argv[2])
