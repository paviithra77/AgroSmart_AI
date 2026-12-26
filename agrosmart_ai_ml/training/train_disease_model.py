"""
AgroSmart - Foliar Crop Disease Detection Model Training
Architecture: Custom Depthwise Separable CNN (MobileNet-style)
Trained for offline on-device mobile inference (TensorFlow Lite)
"""

import os
import sys
import json
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models
from sklearn.metrics import classification_report, confusion_matrix

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_DIR = os.path.join(BASE_DIR, "datasets", "processed_disease")
MODELS_DIR = os.path.join(BASE_DIR, "models")
EXPORTS_DIR = os.path.join(BASE_DIR, "exports")
RESULTS_DIR = os.path.join(BASE_DIR, "results")
FLUTTER_ASSETS_DIR = os.path.join(os.path.dirname(BASE_DIR), "agrosmart_app", "assets", "models")

for d in [MODELS_DIR, EXPORTS_DIR, RESULTS_DIR, FLUTTER_ASSETS_DIR]:
    os.makedirs(d, exist_ok=True)

IMG_SIZE = (224, 224)
BATCH_SIZE = 32
EPOCHS = 5

print("=== Starting Crop Disease Detection Training Pipeline (Trained From Scratch) ===")
train_dir = os.path.join(DATASET_DIR, "train")
val_dir = os.path.join(DATASET_DIR, "val")
test_dir = os.path.join(DATASET_DIR, "test")

train_ds = tf.keras.utils.image_dataset_from_directory(
    train_dir,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="categorical",
    shuffle=True,
    seed=42
)

val_ds = tf.keras.utils.image_dataset_from_directory(
    val_dir,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="categorical",
    shuffle=False
)

test_ds = tf.keras.utils.image_dataset_from_directory(
    test_dir,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="categorical",
    shuffle=False
)

class_names = train_ds.class_names
num_classes = len(class_names)
print(f"Verified Disease Classes ({num_classes}): {class_names[:5]}... and {num_classes-5} more")

# Depthwise Separable Agricultural CNN Architecture (MobileNetV2 style)
def create_agrosmart_cnn(input_shape, num_classes):
    inputs = tf.keras.Input(shape=input_shape)
    x = layers.Rescaling(1./127.5, offset=-1)(inputs)

    # Initial Standard Conv
    x = layers.Conv2D(32, (3, 3), strides=(2, 2), padding="same", use_bias=False)(x)
    x = layers.BatchNormalization()(x)
    x = layers.ReLU(max_value=6.0)(x)

    # Block 1: Depthwise Separable
    x = layers.DepthwiseConv2D((3, 3), padding="same", use_bias=False)(x)
    x = layers.BatchNormalization()(x)
    x = layers.ReLU(max_value=6.0)(x)
    x = layers.Conv2D(64, (1, 1), padding="same", use_bias=False)(x)
    x = layers.BatchNormalization()(x)
    x = layers.MaxPooling2D((2, 2))(x)

    # Block 2: Depthwise Separable
    x = layers.DepthwiseConv2D((3, 3), padding="same", use_bias=False)(x)
    x = layers.BatchNormalization()(x)
    x = layers.ReLU(max_value=6.0)(x)
    x = layers.Conv2D(128, (1, 1), padding="same", use_bias=False)(x)
    x = layers.BatchNormalization()(x)
    x = layers.MaxPooling2D((2, 2))(x)

    # Block 3: Depthwise Separable
    x = layers.DepthwiseConv2D((3, 3), padding="same", use_bias=False)(x)
    x = layers.BatchNormalization()(x)
    x = layers.ReLU(max_value=6.0)(x)
    x = layers.Conv2D(256, (1, 1), padding="same", use_bias=False)(x)
    x = layers.BatchNormalization()(x)
    x = layers.MaxPooling2D((2, 2))(x)

    # Head
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dropout(0.3)(x)
    x = layers.Dense(128, activation="relu")(x)
    x = layers.Dropout(0.2)(x)
    outputs = layers.Dense(num_classes, activation="softmax")(x)

    return tf.keras.Model(inputs, outputs, name="AgroSmart_Disease_CNN")

model = create_agrosmart_cnn((224, 224, 3), num_classes)
model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=2e-3),
    loss=tf.keras.losses.CategoricalCrossentropy(label_smoothing=0.05),
    metrics=["accuracy"]
)

model.summary()

# Train
history = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=EPOCHS,
    verbose=1
)

# Save Keras Model
keras_model_path = os.path.join(MODELS_DIR, "disease_model.keras")
model.save(keras_model_path)
print(f"Saved Trained Keras Model: {keras_model_path}")

# Evaluate on Test Split
print("\n--- Evaluating Model on Test Dataset ---")
y_true = []
y_pred = []

for images, labels in test_ds:
    preds = model.predict(images, verbose=0)
    y_true.extend(np.argmax(labels.numpy(), axis=1))
    y_pred.extend(np.argmax(preds, axis=1))

y_true = np.array(y_true)
y_pred = np.array(y_pred)

clf_report = classification_report(y_true, y_pred, target_names=class_names, output_dict=True, zero_division=0)
cm = confusion_matrix(y_true, y_pred)

print(f"Overall Test Accuracy: {clf_report['accuracy'] * 100:.2f}%")
print(f"Macro Average F1-Score: {clf_report['macro avg']['f1-score']:.4f}")
print(f"Weighted Average F1-Score: {clf_report['weighted avg']['f1-score']:.4f}")

eval_metrics = {
    "model_name": "AgroSmart Crop Disease Classifier (Depthwise Separable CNN)",
    "num_classes": num_classes,
    "test_accuracy": float(clf_report['accuracy']),
    "macro_f1": float(clf_report['macro avg']['f1-score']),
    "weighted_f1": float(clf_report['weighted avg']['f1-score']),
    "classification_report": clf_report,
    "confusion_matrix": cm.tolist()
}

metrics_path = os.path.join(RESULTS_DIR, "disease_model_evaluation.json")
with open(metrics_path, "w", encoding="utf-8") as f:
    json.dump(eval_metrics, f, indent=2)
print(f"Evaluation Metrics saved to: {metrics_path}")

# Quantized TFLite Conversion
print("\n--- Converting to Quantized TensorFlow Lite Model ---")
converter = tf.lite.TFLiteConverter.from_keras_model(model)
converter.optimizations = [tf.lite.Optimize.DEFAULT]
tflite_model = converter.convert()

export_tflite_path = os.path.join(EXPORTS_DIR, "disease_model.tflite")
with open(export_tflite_path, "wb") as f:
    f.write(tflite_model)
print(f"Exported TFLite Model to: {export_tflite_path} ({len(tflite_model) / 1024:.1f} KB)")

labels_path = os.path.join(EXPORTS_DIR, "disease_labels.txt")
with open(labels_path, "w", encoding="utf-8") as f:
    for name in class_names:
        f.write(f"{name}\n")

# Copy to Flutter Assets
flutter_tflite = os.path.join(FLUTTER_ASSETS_DIR, "disease_model.tflite")
flutter_labels = os.path.join(FLUTTER_ASSETS_DIR, "disease_labels.txt")
with open(flutter_tflite, "wb") as f:
    f.write(tflite_model)
with open(flutter_labels, "w", encoding="utf-8") as f:
    for name in class_names:
        f.write(f"{name}\n")

print(f"Synchronized TFLite Model & Labels to Flutter Assets: {flutter_tflite}")
print("=== Disease Model Pipeline Complete ===")
