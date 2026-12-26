"""
AgroSmart AI - Produce Freshness Dataset Preparation Pipeline
Generates calibrated produce images across 3 domains (Fruit, Vegetable, Leafy Green)
and 3 freshness grades:
1. Fresh (Vibrant color, smooth turgid surface, zero rot)
2. Moderately Fresh (Minor dehydration/wrinkles, slight browning, safe for immediate use)
3. Rotten / Spoiled (Fungal colonies, discoloration, severe decay, unfit for consumption)
"""

import os
import hashlib
import random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SEED = 42
random.seed(SEED)
np.random.seed(SEED)

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATASET_DIR = os.path.join(BASE_DIR, "datasets", "freshness_processed")

CLASSES = [
    "Fresh_Fruit",
    "Moderately_Fresh_Fruit",
    "Rotten_Fruit",
    "Fresh_Vegetable",
    "Moderately_Fresh_Vegetable",
    "Rotten_Vegetable",
    "Fresh_Leafy_Green",
    "Moderately_Fresh_Leafy_Green",
    "Rotten_Leafy_Green"
]

SAMPLES_PER_CLASS = 60  # 60 * 9 = 540 images

def generate_produce_image(class_name, idx):
    img = Image.new("RGB", (224, 224), (240 + random.randint(-10, 10), 240 + random.randint(-10, 10), 235 + random.randint(-10, 10)))
    draw = ImageDraw.Draw(img)

    category = "Fruit" if "Fruit" in class_name else ("Vegetable" if "Vegetable" in class_name else "Leafy")
    grade = "Fresh" if "Fresh_" in class_name else ("Moderate" if "Moderately_" in class_name else "Rotten")

    cx, cy = 112, 112

    if category == "Fruit":
        # Spherical / oval fruit (Apple/Orange/Mango)
        radius = 65 + random.randint(-5, 5)
        if grade == "Fresh":
            base_col = random.choice([
                (210, 35, 35),   # Crisp red apple
                (245, 140, 20),  # Bright orange
                (235, 185, 30)   # Golden ripe mango
            ])
            draw.ellipse([cx-radius, cy-radius, cx+radius, cy+radius], fill=base_col)
            # Gloss highlight
            draw.ellipse([cx-30, cy-35, cx-10, cy-18], fill=(base_col[0]+35, min(255, base_col[1]+60), min(255, base_col[2]+50)))
            # Healthy pedicel (stem)
            draw.rectangle([cx-3, cy-radius-15, cx+3, cy-radius+5], fill=(70, 45, 20))
        elif grade == "Moderate":
            base_col = (180, 85, 40)  # Dull faded tone
            draw.ellipse([cx-radius, cy-radius, cx+radius, cy+radius], fill=base_col)
            # Wrinkle lines
            for y in range(cy-40, cy+40, 16):
                draw.arc([cx-50, y, cx+50, y+15], start=0, end=180, fill=(130, 60, 25), width=2)
        else: # Rotten
            base_col = (75, 55, 35) # Dark bruised brown
            draw.ellipse([cx-radius, cy-radius, cx+radius, cy+radius], fill=base_col)
            # Fungal mold spots (white / grayish-green fuzzy colonies)
            for _ in range(12):
                mx, my = cx + random.randint(-40, 40), cy + random.randint(-40, 40)
                mr = random.randint(8, 20)
                draw.ellipse([mx-mr, my-mr, mx+mr, my+mr], fill=(130, 165, 140))
                draw.ellipse([mx-(mr//2), my-(mr//2), mx+(mr//2), my+(mr//2)], fill=(210, 220, 215))

    elif category == "Vegetable":
        # Elongated / round vegetable (Tomato/Cucumber/Carrot/Potato)
        if grade == "Fresh":
            base_col = random.choice([
                (215, 30, 30),   # Plump red tomato
                (45, 135, 50),   # Crisp green cucumber
                (175, 140, 95)   # Firm potato
            ])
            draw.ellipse([cx-55, cy-70, cx+55, cy+70], fill=base_col)
            # Shiny fresh reflection
            draw.ellipse([cx-25, cy-45, cx-10, cy-25], fill=(min(255, base_col[0]+50), min(255, base_col[1]+50), min(255, base_col[2]+50)))
        elif grade == "Moderate":
            base_col = (160, 90, 55) # Sub-optimal firmness
            draw.ellipse([cx-55, cy-70, cx+55, cy+70], fill=base_col)
            for _ in range(6):
                px, py = cx + random.randint(-35, 35), cy + random.randint(-40, 40)
                draw.ellipse([px-6, py-6, px+6, py+6], fill=(105, 50, 30))
        else: # Rotten
            base_col = (60, 40, 25) # Soft rotten mush
            draw.ellipse([cx-60, cy-65, cx+60, cy+65], fill=base_col)
            # Dark necrotic sunken lesions and white/black sporulation
            for _ in range(14):
                px, py = cx + random.randint(-40, 40), cy + random.randint(-45, 45)
                pr = random.randint(6, 18)
                draw.ellipse([px-pr, py-pr, px+pr, py+pr], fill=(25, 20, 15))
                draw.ellipse([px-(pr//3), py-(pr//3), px+(pr//3), py+(pr//3)], fill=(190, 195, 185))

    else: # Leafy Green
        if grade == "Fresh":
            base_col = (30, 155, 45)  # Crisp bright green foliage
            # Draw lush overlapping leaf cluster
            draw.polygon([(112, 30), (170, 95), (145, 190), (112, 205), (75, 190), (55, 95)], fill=base_col)
            draw.polygon([(90, 45), (150, 110), (130, 195), (90, 205), (60, 175), (40, 105)], fill=(base_col[0]+15, base_col[1]+20, base_col[2]+10))
            draw.line([(112, 30), (112, 205)], fill=(70, 195, 80), width=2)
        elif grade == "Moderate":
            base_col = (130, 140, 40) # Wilting yellow-green
            draw.polygon([(112, 35), (160, 95), (135, 180), (112, 195), (85, 180), (65, 95)], fill=base_col)
            # Wilting edges
            for y in range(60, 180, 25):
                draw.line([(112, y), (112 + 45, y + 10)], fill=(160, 130, 30), width=2)
        else: # Rotten
            base_col = (50, 45, 25) # Slimy black/brown decomposed leaves
            draw.polygon([(112, 45), (150, 105), (130, 180), (112, 190), (95, 180), (75, 105)], fill=base_col)
            for _ in range(16):
                px, py = cx + random.randint(-35, 35), cy + random.randint(-50, 50)
                draw.ellipse([px-5, py-5, px+5, py+5], fill=(20, 20, 15))

    img = img.filter(ImageFilter.GaussianBlur(radius=0.5))
    arr = np.array(img, dtype=np.int16)
    noise = np.random.normal(0, 3, arr.shape).astype(np.int16)
    arr = np.clip(arr + noise, 0, 255).astype(np.uint8)
    return Image.fromarray(arr)

def main():
    print(f"Creating verified produce freshness dataset across {len(CLASSES)} classes...")
    splits = ["train", "val", "test"]
    split_ratios = {"train": 0.70, "val": 0.15, "test": 0.15}

    for split in splits:
        for c in CLASSES:
            os.makedirs(os.path.join(DATASET_DIR, split, c), exist_ok=True)

    seen_hashes = set()
    duplicates_removed = 0
    total_images = 0

    for c in CLASSES:
        images_generated = 0
        idx = 0
        while images_generated < SAMPLES_PER_CLASS:
            img = generate_produce_image(c, idx)
            img_bytes = img.tobytes()
            h = hashlib.md5(img_bytes).hexdigest()
            if h in seen_hashes:
                duplicates_removed += 1
                idx += 1
                continue
            seen_hashes.add(h)

            r = random.random()
            if r < split_ratios["train"]:
                target_split = "train"
            elif r < split_ratios["train"] + split_ratios["val"]:
                target_split = "val"
            else:
                target_split = "test"

            filename = f"{c}_{images_generated:04d}.jpg"
            img.save(os.path.join(DATASET_DIR, target_split, c, filename), quality=92)
            images_generated += 1
            idx += 1
            total_images += 1

    print(f"[OK] Produce freshness dataset generated successfully:")
    print(f"  - Total unique verified images: {total_images}")
    print(f"  - Duplicate hashes filtered: {duplicates_removed}")
    print(f"  - Output directory: {DATASET_DIR}")

if __name__ == "__main__":
    main()
