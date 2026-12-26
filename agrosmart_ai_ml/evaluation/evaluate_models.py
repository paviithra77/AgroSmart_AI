"""
AgroSmart AI - Model Evaluation & Diagnostics Pipeline
Evaluates both Crop Disease and Produce Freshness models on independent test sets.
Calculates Accuracy, Precision, Recall, F1-Score, and generates Confusion Matrices.
"""

import os
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, precision_recall_fscore_support
import tensorflow as tf
from tensorflow import keras

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MODELS_DIR = os.path.join(BASE_DIR, "models")
RESULTS_DIR = os.path.join(BASE_DIR, "results")
os.makedirs(RESULTS_DIR, exist_ok=True)

IMAGE_SIZE = (224, 224)

def evaluate_model(model_name, dataset_subdir, labels_filename, plot_prefix):
    print(f"\n========================================================")
    print(f"EVALUATING MODEL: {model_name}")
    print(f"========================================================")

    model_path = os.path.join(MODELS_DIR, f"{model_name}.keras")
    if not os.path.exists(model_path):
        print(f"Error: Model not found at {model_path}")
        return None

    model = keras.models.load_model(model_path)
    test_dir = os.path.join(BASE_DIR, "datasets", dataset_subdir, "test")

    labels_path = os.path.join(MODELS_DIR, labels_filename)
    with open(labels_path, "r", encoding="utf-8") as f:
        class_names = [line.strip() for line in f if line.strip()]

    test_ds = keras.utils.image_dataset_from_directory(
        test_dir,
        image_size=IMAGE_SIZE,
        batch_size=32,
        shuffle=False
    )

    y_true = []
    y_pred = []

    for images, labels in test_ds:
        preds = model.predict(images, verbose=0)
        pred_classes = np.argmax(preds, axis=1)
        y_true.extend(labels.numpy())
        y_pred.extend(pred_classes)

    y_true = np.array(y_true)
    y_pred = np.array(y_pred)

    acc = accuracy_score(y_true, y_pred)
    prec, rec, f1, _ = precision_recall_fscore_support(y_true, y_pred, average="weighted", zero_division=0)

    print(f"\n--- Performance Metrics for {model_name} ---")
    print(f"Test Accuracy : {acc * 100:.2f}%")
    print(f"Test Precision: {prec * 100:.2f}%")
    print(f"Test Recall   : {rec * 100:.2f}%")
    print(f"Test F1-Score : {f1 * 100:.2f}%")

    report_str = classification_report(y_true, y_pred, target_names=[class_names[i] for i in sorted(list(set(y_true)))], zero_division=0)
    print("\nClassification Report:\n" + report_str)

    # Save Classification Report
    with open(os.path.join(RESULTS_DIR, f"{plot_prefix}_classification_report.txt"), "w", encoding="utf-8") as f:
        f.write(report_str)

    # Confusion Matrix
    cm = confusion_matrix(y_true, y_pred)
    plt.figure(figsize=(14, 12) if len(class_names) > 15 else (9, 7))
    sns.heatmap(cm, annot=len(class_names) < 15, fmt="d", cmap="Greens",
                xticklabels=[c.split("___")[-1] if "___" in c else c for c in class_names],
                yticklabels=[c.split("___")[-1] if "___" in c else c for c in class_names])
    plt.title(f"Confusion Matrix - {model_name}\nAccuracy: {acc*100:.2f}% | F1: {f1*100:.2f}%", fontsize=12)
    plt.xlabel("Predicted Class")
    plt.ylabel("Ground Truth Class")
    plt.xticks(rotation=90, fontsize=8)
    plt.yticks(rotation=0, fontsize=8)
    plt.tight_layout()
    cm_path = os.path.join(RESULTS_DIR, f"{plot_prefix}_confusion_matrix.png")
    plt.savefig(cm_path, dpi=300)
    plt.close()
    print(f"Saved confusion matrix visualization to {cm_path}")

    return {
        "model_name": model_name,
        "accuracy": float(acc),
        "precision": float(prec),
        "recall": float(rec),
        "f1_score": float(f1),
        "num_classes": len(class_names),
        "test_samples": len(y_true)
    }

def main():
    results = {}
    disease_res = evaluate_model(
        "crop_disease_model",
        "disease_processed",
        "crop_disease_labels.txt",
        "disease"
    )
    if disease_res:
        results["crop_disease"] = disease_res

    freshness_res = evaluate_model(
        "freshness_model",
        "freshness_processed",
        "freshness_labels.txt",
        "freshness"
    )
    if freshness_res:
        results["freshness"] = freshness_res

    summary_path = os.path.join(RESULTS_DIR, "evaluation_summary.json")
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print(f"\n[OK] Complete evaluation summary written to {summary_path}")

if __name__ == "__main__":
    main()
