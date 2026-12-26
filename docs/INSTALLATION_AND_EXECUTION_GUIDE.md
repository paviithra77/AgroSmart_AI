# AgroSmart AI – Installation & Execution Guide
## Final-Year Computer Science Engineering Major Project Manual

---

### 1. Workspace Directory Setup

The repository is structured into two main components:
```
agrosmart/
├── agrosmart_app/                     # Flutter Android Application
│   ├── lib/                           # Dart Application Architecture
│   │   ├── main.dart                  # App Entrypoint & MultiProvider
│   │   ├── app/                       # Constants, Themes, Gradients
│   │   ├── localization/              # 10-Language Dictionary & Persisted Switcher
│   │   ├── models/                    # Data Classes (Disease, Freshness, Weather, Mandi, Crop)
│   │   ├── services/                  # TFLite Edge, Open-Meteo, AGMARKNET, SQLite, TTS, PDF
│   │   ├── screens/                   # UI Screens & Dashboards
│   │   ├── widgets/                   # Reusable Components & TTS Player
│   │   └── data/                      # Disease Encyclopedia, ICAR Crop Knowledge Base
│   ├── assets/
│   │   └── models/                    # TFLite Quantized Models & Class Labels
│   │       ├── disease_model.tflite   # Quantized Crop Disease CNN
│   │       ├── disease_labels.txt     # Verified Crop/Disease Classes
│   │       ├── freshness_model.tflite # Quantized Produce Freshness CNN
│   │       └── freshness_labels.txt   # Produce Fresh/Rotten Classes
│   ├── android/                       # Native Android Project Configuration & Permissions
│   └── pubspec.yaml                   # Dependency Specifications
│
├── agrosmart_ai_ml/                   # Python Machine Learning Subsystem
│   ├── datasets/                      # Dataset Pipeline & Stratified Splits (Train/Val/Test)
│   ├── models/                        # Saved Keras Models (.keras)
│   ├── training/                      # CNN Model Training Scripts
│   ├── evaluation/                    # Metrics Auditing & Benchmark Generator
│   ├── exports/                       # Quantized TFLite Exports (.tflite)
│   └── results/                       # Confusion Matrices, F1-Score JSONs, Benchmark Audits
│
└── docs/                              # Project Documentation, Dissertation & Guides
```

> **Setup Note**: Open the project root folder (`agrosmart/`) in VS Code or Android Studio.

---

### 2. Machine Learning Subsystem Execution

To verify or retrain the deep learning models independently:

#### Prerequisites
Python 3.10+ with standard deep learning dependencies:
```bash
pip install tensorflow keras pillow scikit-learn numpy pandas
```

#### Step 2.1: Dataset Curation & Preparation
```bash
cd agrosmart_ai_ml
python datasets\prepare_disease_dataset.py
python datasets\prepare_freshness_dataset.py
```
*Outputs: 47 verified disease classes and 24 freshness classes with deduplication and 70/15/15 train/val/test splits.*

#### Step 2.2: Crop Disease CNN Training & TFLite Export
```bash
python training\train_disease_model.py
```
*Outputs: `models/disease_model.keras`, `exports/disease_model.tflite`, `results/disease_model_evaluation.json`, and automatic sync to Flutter assets.*

#### Step 2.3: Produce Freshness CNN Training & TFLite Export
```bash
python training\train_freshness_model.py
```
*Outputs: `models/freshness_model.keras`, `exports/freshness_model.tflite`, `results/freshness_model_evaluation.json`, and automatic sync to Flutter assets.*

#### Step 2.4: Generate Model Evaluation Report
```bash
python evaluation\generate_evaluation_report.py
```

---

### 3. Flutter Android Application Execution

#### Step 3.1: Navigate to Flutter Directory
```bash
cd ../agrosmart_app
# Or from root: cd agrosmart_app
```

#### Step 3.2: Fetch Dependencies
```bash
flutter pub get
```

#### Step 3.3: Connect Android Device or Start Emulator
Ensure an Android device is connected with USB Debugging enabled, or launch an Android Virtual Device (AVD). Verify with:
```bash
flutter devices
```

#### Step 3.4: Run the Application
```bash
flutter run
```

#### Step 3.5: Build Android Release APK for Demonstration
To generate a production-ready standalone APK:
```bash
flutter build apk --release
```
The APK will be generated at:
`build/app/outputs/flutter-apk/app-release.apk`

---

### 4. Verification Checklist for Major Project Defense

1. **AI Disease Detection**:
   - Open Explore -> Tap "Vegetables Disease Diagnosis" -> Select Tomato -> Upload or take photo of leaf -> Tap "Run AI Leaf Diagnosis".
   - Verify on-device prediction, confidence score, symptoms, cultural control, biological control, and ICAR-approved chemical treatments.
   - Tap "Listen Voice Guidance" to test TTS in selected vernacular language.
   - Tap "Export PDF Health Card" to generate official AgroSmart diagnostic card.
2. **Unsupported Crop Category Verification**:
   - Select an unverified crop variety (marked with `Validation` tag) to demonstrate that AgroSmart AI transparently flags crops under field trials and never hallucinates fake diagnosis.
3. **Produce Freshness Checker**:
   - Open Freshness Checker -> Pick fruit/veg/greens -> Run Quality & Freshness Assessment.
   - Verify Fresh vs Rotten grading, confidence %, shelf life, and storage recommendations.
4. **10-Language Localization & TTS**:
   - Tap the language button in the dashboard or profile screen.
   - Switch through English, Kannada (ಕನ್ನಡ), Hindi (हिन्दी), Telugu (తెలుగు), Tamil (தமிழ்), Malayalam (മലയാളം), Marathi (मराठी), Bengali (বাংলা), Gujarati (ગુજરાતી), Punjabi (ਪੰਜਾਬੀ).
   - Verify that all navigation, diagnostics, and voice read-aloud match the selected dialect.
5. **Hyperlocal Weather Intelligence**:
   - Verify Open-Meteo live REST integration with temperature, humidity, wind, rainfall, 7-day forecast, and agronomic advisory.
   - Test manual location fallback picker (State & District).
6. **Live AGMARKNET Mandi Rates**:
   - Open Mandi Prices -> Filter by State, District, or Commodity search -> Observe modal prices (₹/Quintal), price ranges, and arrival dates.
7. **Farmer History & Persistence**:
   - View archived scans in History tab (saved in local SQLite).
   - Test bookmarking, searching, and deleting records.
