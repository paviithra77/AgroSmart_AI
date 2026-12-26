import math
from PIL import Image, ImageDraw, ImageFont
import os

def create_svg_logo(output_path):
    svg_content = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <radialGradient id="bgGrad" cx="50%" cy="35%" r="65%">
      <stop offset="0%" stop-color="#1B5E3C" />
      <stop offset="50%" stop-color="#0F3826" />
      <stop offset="100%" stop-color="#071910" />
    </radialGradient>
    <linearGradient id="goldGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FDE047" />
      <stop offset="50%" stop-color="#EAB308" />
      <stop offset="100%" stop-color="#CA8A04" />
    </linearGradient>
    <linearGradient id="leafGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#86EFAC" />
      <stop offset="40%" stop-color="#22C55E" />
      <stop offset="100%" stop-color="#15803D" />
    </linearGradient>
    <linearGradient id="leafGrad2" x1="100%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#4ADE80" />
      <stop offset="60%" stop-color="#16A34A" />
      <stop offset="100%" stop-color="#14532D" />
    </linearGradient>
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="8" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
  </defs>

  <!-- Outer Rounded Badge Base -->
  <rect x="24" y="24" width="464" height="464" rx="100" fill="url(#bgGrad)" stroke="url(#goldGrad)" stroke-width="8" />
  
  <!-- Subtle Inner Ring -->
  <circle cx="256" cy="256" r="200" fill="none" stroke="#22C55E" stroke-opacity="0.25" stroke-width="2" stroke-dasharray="8 6" />

  <!-- Neural AI Nodes & Circuit Veins (Background) -->
  <g stroke="#86EFAC" stroke-opacity="0.6" stroke-width="3" stroke-linecap="round">
    <line x1="256" y1="380" x2="256" y2="280" />
    <line x1="256" y1="280" x2="190" y2="230" />
    <line x1="256" y1="280" x2="322" y2="230" />
    <line x1="190" y1="230" x2="140" y2="180" />
    <line x1="190" y1="230" x2="180" y2="130" />
    <line x1="322" y1="230" x2="372" y2="180" />
    <line x1="322" y1="230" x2="332" y2="130" />
    <line x1="256" y1="280" x2="256" y2="160" />
    <line x1="256" y1="160" x2="256" y2="90" />
  </g>

  <!-- Glowing Neural Nodes -->
  <g fill="#FDE047" filter="url(#glow)">
    <circle cx="256" cy="380" r="10" fill="#EAB308" />
    <circle cx="256" cy="280" r="9" />
    <circle cx="190" cy="230" r="7" />
    <circle cx="322" cy="230" r="7" />
    <circle cx="140" cy="180" r="6" />
    <circle cx="180" cy="130" r="6" />
    <circle cx="372" cy="180" r="6" />
    <circle cx="332" cy="130" r="6" />
    <circle cx="256" cy="160" r="8" />
    <circle cx="256" cy="90" r="11" fill="#4ADE80" />
  </g>

  <!-- Left Stylized Leaf (Agriculture) -->
  <path d="M 256 380 C 170 340 100 240 140 140 C 190 190 230 250 256 280 Z" fill="url(#leafGrad)" opacity="0.95" />

  <!-- Right Stylized Leaf (Intelligence) -->
  <path d="M 256 380 C 342 340 412 240 372 140 C 322 190 282 250 256 280 Z" fill="url(#leafGrad2)" opacity="0.95" />

  <!-- Center Sprout Shoot -->
  <path d="M 256 380 C 240 260 250 180 256 100 C 262 180 272 260 256 380 Z" fill="#86EFAC" />

  <!-- Golden Sunburst Crest -->
  <g fill="none" stroke="url(#goldGrad)" stroke-width="4" stroke-linecap="round">
    <path d="M 170 100 A 110 110 0 0 1 342 100" />
    <circle cx="256" cy="90" r="16" fill="url(#goldGrad)" />
  </g>

  <!-- Bottom Banner Arc Text -->
  <path id="textArc" d="M 100 420 A 190 190 0 0 0 412 420" fill="none" />
  <text fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="28" font-weight="900" letter-spacing="4">
    <textPath href="#textArc" startOffset="50%" text-anchor="middle">
      AGROSMART AI
    </textPath>
  </text>
</svg>'''
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(svg_content)
    print(f"Created SVG logo at: {output_path}")

def create_png_logo(output_path, size=(512, 512)):
    w, h = size
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Outer rounded background
    rect_box = [24, 24, w - 24, h - 24]
    
    # Gradient simulation for background
    for r in range(210, 0, -2):
        factor = r / 210.0
        # Dark green gradient
        c_r = int(7 + (27 - 7) * factor)
        c_g = int(25 + (94 - 25) * factor)
        c_b = int(16 + (60 - 16) * factor)
        draw.rounded_rectangle([256 - r, 256 - r, 256 + r, 256 + r], radius=int(r * 0.45), fill=(c_r, c_g, c_b, 255))

    # Outer gold border
    draw.rounded_rectangle([24, 24, w - 24, h - 24], radius=90, outline=(234, 179, 8, 255), width=8)
    draw.rounded_rectangle([32, 32, w - 32, h - 32], radius=84, outline=(253, 224, 71, 140), width=2)

    # Inner circular guide
    draw.ellipse([256 - 190, 256 - 190, 256 + 190, 256 + 190], outline=(34, 197, 94, 80), width=2)

    # Neural circuit lines
    lines = [
        ((256, 380), (256, 280)),
        ((256, 280), (190, 220)),
        ((256, 280), (322, 220)),
        ((190, 220), (140, 170)),
        ((190, 220), (180, 130)),
        ((322, 220), (372, 170)),
        ((322, 220), (332, 130)),
        ((256, 280), (256, 160)),
        ((256, 160), (256, 95))
    ]
    for p1, p2 in lines:
        draw.line([p1, p2], fill=(134, 239, 172, 190), width=4)

    # Left leaf polygon curve approximation
    left_leaf = [
        (256, 380), (210, 340), (160, 280), (140, 200), (150, 150),
        (180, 190), (220, 240), (256, 280)
    ]
    draw.polygon(left_leaf, fill=(34, 197, 94, 220), outline=(134, 239, 172, 255))

    # Right leaf polygon
    right_leaf = [
        (256, 380), (302, 340), (352, 280), (372, 200), (362, 150),
        (332, 190), (292, 240), (256, 280)
    ]
    draw.polygon(right_leaf, fill=(22, 163, 74, 220), outline=(134, 239, 172, 255))

    # Center stalk
    center_stalk = [(252, 380), (252, 100), (260, 100), (260, 380)]
    draw.polygon(center_stalk, fill=(187, 247, 208, 255))

    # Circuit nodes
    nodes = [
        ((256, 380), 12, (234, 179, 8)),
        ((256, 280), 9, (253, 224, 71)),
        ((190, 220), 8, (253, 224, 71)),
        ((322, 220), 8, (253, 224, 71)),
        ((140, 170), 7, (74, 222, 128)),
        ((180, 130), 7, (74, 222, 128)),
        ((372, 170), 7, (74, 222, 128)),
        ((332, 130), 7, (74, 222, 128)),
        ((256, 160), 9, (253, 224, 71)),
        ((256, 95), 15, (74, 222, 128))
    ]
    for pt, r, col in nodes:
        draw.ellipse([pt[0] - r, pt[1] - r, pt[0] + r, pt[1] + r], fill=col, outline=(255, 255, 255, 230), width=2)

    # Golden Sun arc at top
    draw.arc([256 - 90, 95 - 90, 256 + 90, 95 + 90], start=210, end=330, fill=(253, 224, 71, 240), width=4)

    # Text at bottom
    try:
        font = ImageFont.truetype("arial.ttf", 30)
    except:
        font = ImageFont.load_default()
    
    text = "AGROSMART AI"
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    draw.text(((w - tw) // 2, 428), text, fill=(255, 255, 255, 255), font=font)

    img.save(output_path, "PNG")
    print(f"Created PNG logo at: {output_path}")

    # Also save an icon size 192x192
    icon_path = os.path.join(os.path.dirname(output_path), "logo_icon.png")
    img_icon = img.resize((192, 192), Image.Resampling.LANCZOS)
    img_icon.save(icon_path, "PNG")
    print(f"Created PNG icon at: {icon_path}")

if __name__ == "__main__":
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")
    os.makedirs(out_dir, exist_ok=True)
    create_svg_logo(os.path.join(out_dir, "logo.svg"))
    create_png_logo(os.path.join(out_dir, "logo.png"))
