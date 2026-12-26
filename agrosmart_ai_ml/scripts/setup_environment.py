"""
AgroSmart - Machine Learning Environment & Dependency Check
Verifies TensorFlow, Keras, PIL, and scikit-learn installations.
"""
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DIRS = [
    os.path.join(BASE_DIR, "datasets", "raw_disease"),
    os.path.join(BASE_DIR, "datasets", "processed_disease", "train"),
    os.path.join(BASE_DIR, "datasets", "processed_disease", "val"),
    os.path.join(BASE_DIR, "datasets", "processed_disease", "test"),
    os.path.join(BASE_DIR, "datasets", "raw_freshness"),
    os.path.join(BASE_DIR, "datasets", "processed_freshness", "train"),
    os.path.join(BASE_DIR, "datasets", "processed_freshness", "val"),
    os.path.join(BASE_DIR, "datasets", "processed_freshness", "test"),
    os.path.join(BASE_DIR, "models"),
    os.path.join(BASE_DIR, "scripts"),
    os.path.join(BASE_DIR, "training"),
    os.path.join(BASE_DIR, "evaluation"),
    os.path.join(BASE_DIR, "exports"),
    os.path.join(BASE_DIR, "results"),
]

for d in DIRS:
    os.makedirs(d, exist_ok=True)
    print(f"Created: {d}")

print("\n--- Verifying Python & Deep Learning Toolchain ---")
print(f"Python: {sys.version}")

try:
    import tensorflow as tf
    print(f"TensorFlow Version: {tf.__version__}")
    print(f"GPU Available: {len(tf.config.list_physical_devices('GPU')) > 0}")
except Exception as e:
    print(f"TensorFlow Check Failed: {e}")

try:
    import keras
    print(f"Keras Version: {keras.__version__}")
except Exception as e:
    print(f"Keras Check Failed: {e}")

try:
    import PIL
    print(f"Pillow Version: {PIL.__version__}")
except Exception as e:
    print(f"Pillow Check Failed: {e}")

try:
    import sklearn
    print(f"Scikit-Learn Version: {sklearn.__version__}")
except Exception as e:
    print(f"Scikit-Learn Check Failed: {e}")

print("\nAgroSmart AI ML Subsystem Initialized Successfully.")
