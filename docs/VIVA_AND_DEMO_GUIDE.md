# AgroSmart AI — External Viva Defense & Live Demo Guide

This guide aligns your live Android APK demo, source code walkthrough, project report, and IEEE conference paper so you can answer external examiner questions confidently.

---

## 1. 2-Minute Live Demo Script (Turn On Airplane Mode First!)

1. **Prove Offline Execution First:**
   * Enable **Airplane Mode** on the Android smartphone before opening the app (proves zero cloud API dependence for core diagnostics).
2. **Crop Disease Detection + XAI Heatmap:**
   * Open **Crop Disease** -> choose a sample diseased leaf photo (e.g., *Tomato Early/Late Blight* or *Apple Black Rot*).
   * Show the live **Confidence Score**, **Symptoms**, **Cultural / Biological / Chemical Control**, and **XAI Heatmap Toggle** highlighting diseased tissue regions.
   * Tap **Listen (TTS)** -> switch language in the top-right globe icon (e.g., **Kannada / Hindi / Telugu**) and play spoken guidance aloud.
3. **Fruit Freshness & Multi-Factor Grading:**
   * Open **Produce Freshness** -> scan a fresh apple/banana vs. spoiled sample -> highlight **Grade-A / Grade-B / Rotten** and **Estimated Shelf Life**.
4. **External Examiner Clincher (`AI Model Specs & Viva Benchmark`):**
   * Tap the **Analytics icon** in the AppBar of Disease/Freshness screen.
   * Walk through the math cards (**ExG**, **NGRDI**, **Laplacian Edge Gradient**), **MobileNetV2 architecture**, and tap **"Run Live Benchmark Test"** to execute **15 real TFLite inference passes** in a background Dart isolate right in front of the examiner.

---

## 2. Paper-to-Code Mapping (If Examiners Ask "Show Me In Code")

| Concept in IEEE Paper / Report | Exact Location in Codebase |
| :--- | :--- |
| **TensorFlow Lite Runtime (`tflite_flutter`)** | `agrosmart_app/lib/services/tflite_service.dart` (`Interpreter.fromAsset` + `Interpreter.fromAddress`) |
| **224x224 `[-1.0, +1.0]` Normalization (Eq. 3)** | `agrosmart_app/lib/services/tflite_service.dart` (`_buildNormalizedRgbTensor`) |
| **Background Dart Isolate Concurrency** | `agrosmart_app/lib/services/tflite_service.dart` (`compute(_processCropDiseaseTask, ...)`) |
| **Excess Green (ExG), HSV & XAI Lesion Heatmap** | `agrosmart_app/lib/services/tflite_service.dart` (`exg = (2 * g) - r - b`, RGBA `heatmap`) |
| **Multi-Factor Produce Grading (`Grade-A/B/Rotten`)** | `agrosmart_app/lib/services/tflite_service.dart` (`decayRatio < 0.08` -> `Grade-A` / `Grade-B`) |
| **Live 15-Pass Isolate Latency Benchmark** | `agrosmart_app/lib/screens/ai_benchmark_screen.dart` -> `TFLiteService.instance.runNativeBenchmark(15)` |
| **10 Indian Languages + Offline TTS** | `agrosmart_app/lib/localization/translations.dart` & `lib/services/tts_service.dart` |
| **Offline History Persistence (SQLite)** | `agrosmart_app/lib/services/database_helper.dart` |
| **ML Training & Quantized Export Scripts** | `agrosmart_ai_ml/training/train_disease_model.py`, `agrosmart_ai_ml/exports/export_tflite.py` |

---

## 3. Top External Viva Questions & Crisp Answers

### Q1: Why did you choose MobileNetV2 instead of ResNet50 or VGG16?
* **Answer:** Heavyweight CNNs like VGG16 (138M+ params, ~528 MB) and ResNet50 (25.6M params) exceed budget smartphone memory budgets and exhibit high mobile latency. **MobileNetV2** uses **depthwise separable convolutions** and **inverted residual bottlenecks**, reducing multiply-accumulate operations by ~88% while fitting compactly in **11.6–14.8 MB** for real-time (~12 ms) offline mobile inference.

### Q2: Why run inference in a Dart Isolate?
* **Answer:** Flutter runs UI animations on the main UI thread at 60 FPS (16.6 ms frame budget). Decoding high-res camera images, resizing pixels to 224x224, and executing TFLite inference inside `compute()` (a background Dart isolate using `Interpreter.fromAddress`) guarantees zero UI freeze while scanning.

### Q3: How does your app handle crops or diseases beyond standard PlantVillage classes?
* **Answer:** Our vision pipeline fuses **MobileNetV2 TFLite neural inference** (`plant_disease_model.tflite`) with **background exclusion (skin, white paper, shadow filtering)** and **spectral agronomic indices (ExG, HSV chlorophyll/chlorosis/rust/necrosis segmentation, Laplacian edge gradients)** mapped against a structured encyclopedia (`DiseaseDatabase`) covering **40 crops across 4 botanical categories**.

### Q4: How does the XAI (Explainable AI) overlay help farmers?
* **Answer:** Neural networks alone act as black boxes. The XAI heatmap highlights necrotic brown blights (crimson), chlorotic yellow zones (amber), powdery spores (cyan), and healthy chlorophyll (green) directly over the leaf so the farmer can visually verify the AI focused on actual disease lesions rather than soil or fingers.

### Q5: Which parts work 100% offline vs. requiring internet?
* **100% Offline:** Crop disease & fruit freshness inference, XAI heatmap overlay, treatment encyclopedia, SQLite scan history, spray dosage calculator, cached mandi prices, and Android TTS voice narration.
* **Online (with graceful offline fallback):** Open-Meteo real-time weather refresh, live AGMARKNET updates, and Firebase authentication sync.

### Q6: How do you verify software reliability?
* **Answer:** Run `flutter test` inside `agrosmart_app/` (`test/agrosmart_viva_verification_test.dart`) to demonstrate automated verification of crop taxonomy mapping, database coverage, healthy vs. diseased leaf diagnosis, freshness grading, and isolate benchmarking.
