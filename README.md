# AgroSmart: On-Device Smart Agriculture & Crop Advisory System

[![Flutter](https://img.shields.io/badge/Flutter-3.x-02569B?logo=flutter&logoColor=white)](https://flutter.dev)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://python.org)
[![TensorFlow Lite](https://img.shields.io/badge/TensorFlow_Lite-Edge_AI-FF6F00?logo=tensorflow&logoColor=white)](https://tensorflow.org/lite)
[![SQLite](https://img.shields.io/badge/SQLite-Local_Storage-003B57?logo=sqlite&logoColor=white)](https://sqlite.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An offline-first Android mobile application and deep learning pipeline designed to assist farmers with on-field foliar crop disease diagnosis, produce freshness assessment, hyperlocal weather forecasting, APMC mandi commodity pricing, and regional language voice guidance.

Developed as a Final-Year Bachelor of Engineering (B.E.) Major Project in Computer Science and Engineering.

---

## 📌 Project Overview

Smallholder farmers frequently face crop yield losses due to delays in identifying plant pathologies and price exploitation due to market information asymmetry. While several digital agriculture tools exist, most rely heavily on continuous high-speed internet connectivity and English-only interfaces, making them impractical in remote rural fields.

**AgroSmart** addresses these issues through:
1. **On-Device Machine Learning**: Foliar disease detection and post-harvest produce freshness grading execute 100% locally on the smartphone via quantized TensorFlow Lite models, requiring zero internet access.
2. **Hyperlocal Weather Intelligence**: 7-day agro-meteorological forecasting and agricultural spraying advisories via Open-Meteo REST APIs.
3. **Mandi Market Rates**: Real-time commodity rates (modal, minimum, maximum ₹/quintal) fetched from the Government of India Open Data Portal (AGMARKNET / `data.gov.in`) with offline caching.
4. **ICAR Agronomic Crop Advisory**: Rule-based recommendation engine matching soil texture, rainfall, and Indian cropping seasons (Kharif, Rabi, Zaid).
5. **Multilingual Text-to-Speech (TTS)**: Complete UI localization and audio read-aloud support across 10 Indian regional languages (English, Kannada, Hindi, Telugu, Tamil, Malayalam, Marathi, Bengali, Gujarati, Punjabi) for semi-literate and illiterate farmers.
6. **Diagnostic Health Cards**: Automated PDF report generation with treatment regimens (cultural, biological, and ICAR-approved chemical dosages) for printing or consultation with local Krishi Vigyan Kendra (KVK) officers.

---

## 🏛 System Architecture

```
                               ┌────────────────────────────────┐
                               │   AgroSmart Android Client     │
                               │   (Flutter / Material 3)       │
                               └───────────────┬────────────────┘
                                               │
               ┌───────────────────────┬───────┴───────────────┬───────────────────────┐
               │                       │                       │                       │
        ┌──────▼──────┐         ┌──────▼──────┐         ┌──────▼──────┐         ┌──────▼──────┐
        │  Edge AI    │         │  Weather    │         │  AGMARKNET  │         │  Local DB   │
        │  Inference  │         │  Service    │         │  Mandi API  │         │  & PDF      │
        │  (TFLite)   │         │(Open-Meteo) │         │(data.gov.in)│         │  (SQLite)   │
        └─────────────┘         └─────────────┘         └─────────────┘         └─────────────┘
               │                       │                       │                       │
      [MobileNet CNN]           [Hourly/7-Day]         [APMC Price Cache]        [Health Card]
```

---

## 📁 Repository Structure

```
agrosmart/
├── agrosmart_app/                     # Flutter Android Application
│   ├── lib/
│   │   ├── app/                       # Constants, Themes, App Routes
│   │   ├── data/                      # Crop knowledge base & disease encyclopedia
│   │   ├── localization/              # 10 Indian language translation dictionaries
│   │   ├── models/                    # Data models (Disease, Freshness, Weather, Mandi)
│   │   ├── screens/                   # 13 Application UI screens
│   │   ├── services/                  # TFLite, Weather, Mandi, SQLite, TTS, PDF
│   │   ├── utils/                     # Formatting & date/currency helpers
│   │   ├── widgets/                   # Reusable UI widgets & audio player controls
│   │   └── main.dart                  # Application entry point
│   ├── assets/
│   │   ├── models/                    # Bundled TFLite models and label maps
│   │   └── images/                    # UI icons and branding assets
│   ├── android/                       # Native Android build configuration & permissions
│   └── pubspec.yaml                   # Flutter dependencies specification
│
├── agrosmart_ai_ml/                   # Machine Learning Training Subsystem
│   ├── datasets/                      # Dataset ingestion and preprocessing scripts
│   ├── training/                      # Model definition and training pipelines
│   ├── evaluation/                    # Confusion matrices and benchmark metrics
│   ├── exports/                       # Quantized .tflite model exports
│   └── results/                       # Evaluation JSONs and performance plots
│
└── docs/                              # Project documentation & academic report
    ├── AGROSMART_PROJECT_REPORT.md    # Comprehensive Major Project Dissertation
    └── INSTALLATION_AND_EXECUTION_GUIDE.md # Setup and execution manual
```

---

## 🧠 Machine Learning Models

The models are engineered specifically for mobile CPU execution using **Depthwise Separable Convolutions** (MobileNet architecture):

| Property | Foliar Disease Model | Freshness Grading Model |
|---|---|---|
| **Input Shape** | 224 × 224 × 3 RGB | 224 × 224 × 3 RGB |
| **Output Classes** | 47 botanical categories / pathologies | 24 produce freshness states |
| **Architecture** | Depthwise Separable CNN | Depthwise Separable CNN |
| **Optimization** | Label Smoothing ($\alpha=0.05$) + Adam | Categorical Cross-Entropy + Adam |
| **Quantization** | FP16 / Dynamic Range Quantization | FP16 / Dynamic Range Quantization |
| **Model Size** | **~110 KB** | **~107 KB** |
| **Inference Latency** | ~32 ms (on ARM64 mobile hardware) | ~28 ms (on ARM64 mobile hardware) |

---

## 🚀 Quick Start Guide

### 1. Prerequisites
* **Flutter SDK**: `>= 3.0.0` ([Install Flutter](https://docs.flutter.dev/get-started/install))
* **Android Studio** or **VS Code** with Flutter & Dart extensions
* **Android SDK** with USB Debugging enabled on a physical device (or Android Emulator)
* **Python**: `3.10+` (optional, only needed for model retraining)

### 2. Running the Flutter App

```bash
# Clone or navigate to the project directory
cd agrosmart_app

# Install dependencies
flutter pub get

# Check connected Android device
flutter devices

# Run the app in debug mode
flutter run
```

To build a standalone production APK for project viva/demonstration:
```bash
flutter build apk --release
# Output: build/app/outputs/flutter-apk/app-release.apk
```

### 3. (Optional) Retraining ML Models

```bash
cd agrosmart_ai_ml

# Install Python dependencies
pip install tensorflow keras pillow scikit-learn numpy pandas

# Preprocess datasets
python datasets/prepare_disease_dataset.py
python datasets/prepare_freshness_dataset.py

# Train models and export TFLite files
python training/train_disease_model.py
python training/train_freshness_model.py

# Evaluate test metrics
python evaluation/generate_evaluation_report.py
```

---

## 🌐 Multilingual Voice & Accessibility

The app provides native string localization and voice feedback via Android's Text-to-Speech (TTS) engine in:
* English (`en`)
* Kannada (`kn` - ಕನ್ನಡ)
* Hindi (`hi` - हिन्दी)
* Telugu (`te` - తెలుగు)
* Tamil (`ta` - தமிழ்)
* Malayalam (`ml` - മലയാളം)
* Marathi (`mr` - मराठी)
* Bengali (`bn` - বাংলা)
* Gujarati (`gu` - ગુજરાતી)
* Punjabi (`pa` - ਪੰਜਾਬੀ)

---

## 👥 Project Team & Academic Credits

* **Academic Degree:** Bachelor of Engineering in Computer Science & Engineering
* **Project Period:** 2025 – 2026
* **Team Members:**
  * [Student Name 1] (USN / Roll No: `4XX21CSXXX`)
  * [Student Name 2] (USN / Roll No: `4XX21CSXXX`)
  * [Student Name 3] (USN / Roll No: `4XX21CSXXX`)
  * [Student Name 4] (USN / Roll No: `4XX21CSXXX`)
* **Project Guide:** [Guide Name], [Designation], Department of CSE
* **Institution:** [College / University Name]

---

## 📄 License
This project is open-source and available under the [MIT License](LICENSE).
