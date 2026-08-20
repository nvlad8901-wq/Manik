import urllib.request
import os

images = {
    "photo-anastasia.jpg": "https://images.unsplash.com/photo-1544005313-94ddf0286df2?w=800&q=80",
    "photo-maria.jpg": "https://images.unsplash.com/photo-1531746020798-e6953c6e8e04?w=800&q=80",
    "photo-elena.jpg": "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=800&q=80",
    "work1.jpg": "https://images.unsplash.com/photo-1562322140-8baeececf3df?w=800&q=80",
    "work2.jpg": "https://images.unsplash.com/photo-1595476108010-b4d1f10d5e43?w=800&q=80",
    "work3.jpg": "https://images.unsplash.com/photo-1522337660859-02fbefca4702?w=800&q=80",
    "work4.jpg": "https://images.unsplash.com/photo-1620331311520-246422fd82f9?w=800&q=80",
    "work5.jpg": "https://images.unsplash.com/photo-1600948836101-f9ffda59d250?w=800&q=80",
    "work6.jpg": "https://images.unsplash.com/photo-1618331835717-801e976710b2?w=800&q=80",
    "entrance.jpg": "https://images.unsplash.com/photo-1595475207225-428b62bda831?w=1200&q=80"
}

opener = urllib.request.build_opener()
opener.addheaders = [('User-agent', 'Mozilla/5.0')]
urllib.request.install_opener(opener)

for filename, url in images.items():
    filepath = os.path.join(r"c:\Users\Master\Desktop\сайт  мама", filename)
    try:
        urllib.request.urlretrieve(url, filepath)
        print(f"Downloaded {filename}")
    except Exception as e:
        print(f"Failed to download {filename}: {e}")
