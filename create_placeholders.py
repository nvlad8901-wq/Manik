import os

svg_template = """<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<rect width="{width}" height="{height}" fill="#E8DCCB"/>
<text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle" font-family="sans-serif" font-size="{font_size}" fill="#7A6F65">{text}</text>
</svg>"""

images = [
    ("photo-anastasia.svg", 400, 400, "Анастасия", 30),
    ("photo-maria.svg", 400, 400, "Мария", 30),
    ("photo-elena.svg", 400, 400, "Елена", 30),
    ("work1.svg", 300, 300, "Работа 1", 24),
    ("work2.svg", 300, 300, "Работа 2", 24),
    ("work3.svg", 300, 300, "Работа 3", 24),
    ("work4.svg", 300, 300, "Работа 4", 24),
    ("work5.svg", 300, 300, "Работа 5", 24),
    ("work6.svg", 300, 300, "Работа 6", 24),
    ("entrance.svg", 800, 350, "Вход в салон", 40)
]

for filename, w, h, text, fs in images:
    filepath = os.path.join(r"c:\Users\Master\Desktop\сайт  мама", filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(svg_template.format(width=w, height=h, text=text, font_size=fs))
