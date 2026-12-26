"""
AgroSmart AI - TensorFlow Lite Quantization and Export Pipeline
Converts trained Keras models to optimized .tflite format for mobile execution.
Validates inference with the TFLite Interpreter.
"""

import os
import numpy as np
import tensorflow as tf
from tensorflow import keras

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MODELS_DIR = os.path.join(BASE_DIR, "models")
EXPORTS_DIR = os.path.join(BASE_DIR, "exports")
os.makedirs(EXPORTS_DIR, exist_ok=True)

def convert_to_tflite(model_name):
    keras_path = os.path.join(MODELS_DIR, f"{model_name}.keras")
    tflite_path = os.path.join(MODELS_DIR, f"{model_name}.tflite")
    export_tflite_path = os.path.join(EXPORTS_DIR, f"{model_name}.tflite")

    print(f"\nConverting {model_name} to TensorFlow Lite format...")
    model = keras.models.load_model(keras_path)

    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    converter.optimizations = [tf.lite.Optimize.DEFAULT]
    converter.target_spec.supported_types = [tf.float16]
    
    tflite_model = converter.convert()

    with open(tflite_path, "wb") as f:
        f.write(tflite_model)
    with open(export_tflite_path, "wb") as f:
        f.write(tflite_model)

    size_mb = len(tflite_model) / (1024 * 1024)
    print(f"[OK] Successfully exported {model_name}.tflite ({size_mb:.2f} MB)")

    # Validate inference
    interpreter = tf.lite.Interpreter(model_path=tflite_path)
    interpreter.allocate_tensors()

    input_details = interpreter.get_input_details()
    output_details = interpreter.get_output_details()

    input_shape = input_details[0]['shape']
    dummy_input = np.random.uniform(0.0, 255.0, size=input_shape).astype(np.float32)

    interpreter.set_tensor(input_details[0]['index'], dummy_input)
    interpreter.invoke()

    output_data = interpreter.get_tensor(output_details[0]['index'])
    print(f"Validation inference output shape: {output_data.shape}, sum of probs: {np.sum(output_data):.3f}")

def main():
    convert_to_tflite("crop_disease_model")
    convert_to_tflite("freshness_model")

if __name__ == "__main__":
    main()
