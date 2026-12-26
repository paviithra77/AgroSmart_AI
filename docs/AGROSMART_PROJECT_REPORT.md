# AgroSmart: On-Device Smart Agriculture & Crop Advisory System
### Department of Information Science & Engineering (ISE)
**East Point College of Engineering and Technology (EPCET), Bangalore**  
**Academic Year: 2026-27**

---

# Chapter 1
## INTRODUCTION

### 1.1 Background
Agriculture forms the vital socio-economic foundation of the Indian economy, engaging more than fifty percent of the national workforce and sustaining rural livelihoods across diverse agro-ecological zones. In recent years, sustainable crop production has confronted severe challenges arising from unpredictable meteorological fluctuations, emerging phytopathogenic infestations, and the rapid degradation of harvested perishable produce. Smallholder and marginal farmers, who manage over eighty percent of agricultural operational holdings, operate under constrained financial margins where untimely detection of foliage infections can result in extensive harvest losses. Traditional agronomic extension systems face acute personnel shortages, creating substantial latency between disease emergence and official remedial consultation.

Concurrently, the rapid proliferation of affordable Android smartphones equipped with high-resolution image sensors and capable multicore ARM processors provides an effective delivery medium for localized digital agriculture services. Modern computer vision algorithms, especially convolutional neural networks, have shown remarkable diagnostic precision under controlled laboratory evaluations. However, existing commercial agronomic applications remain largely dependent on high-bandwidth cloud computing infrastructure. In rural agrarian belts, cellular connectivity is frequently erratic or absent, causing network timeouts and rendering cloud-reliant mobile diagnostic services ineffective during field operations.

AgroSmart is conceived and engineered as an offline-first, on-device edge artificial intelligence mobile platform designed to bridge this operational gap. By deploying quantized deep learning models directly onto the smartphone, the application achieves rapid, low-latency foliar disease classification across forty-seven verified crop varieties and post-harvest produce freshness grading without requiring active cellular internet access. The system couples vision diagnostics with hyperlocal meteorological advisories, live government mandi wholesale prices, multilingual speech synthesis, and printable agronomic health cards, establishing a reliable decision support tool for farmers in rural environments.

### 1.2 Problem Statement
Smallholder farmers in rural agrarian belts lack timely, offline-capable agronomic diagnostic mechanisms to detect foliar crop pathologies and evaluate produce freshness on-field, resulting in avoidable harvest degradation, excessive pesticide expenditures, and exploitation in agricultural marketing yards due to pricing opacity and language barriers.

### 1.3 Existing system
The prevailing agronomic support framework in India relies primarily on physical Krishi Vigyan Kendra (KVK) extension personnel, agricultural university diagnostic centers, and cloud-hosted commercial mobile applications. In the conventional physical extension mechanism, farmers must collect diseased leaf samples and travel to district agricultural centers, often incurring days of delay during which pathogenic spores proliferate across healthy crops. Cloud-based digital farming applications require users to upload high-resolution leaf images to remote server endpoints for GPU inference.

* **Drawback 1 (Total Cloud Dependency):** Complete failure of inference when mobile network connectivity drops in remote fields.
* **Drawback 2 (High Round-Trip Latency):** Typical end-to-end response times of 4 to 8 seconds over 2G/3G connections, alongside high recurring cloud GPU hosting expenses.
* **Drawback 3 (Vernacular Exclusion):** Predominantly English and Hindi interfaces that alienate semi-literate and regional language speakers across diverse states.
* **Drawback 4 (Isolated Information Silos):** Lack of integrated correlation between foliar disease diagnosis, local APMC mandi commodity prices, and microclimate spraying conditions.

### 1.4 Proposed system
The proposed AgroSmart platform resolves these limitations by executing deep learning computer vision models directly on the client device using optimized TensorFlow Lite runtimes, completely eliminating server reliance during core leaf and produce diagnosis. The platform incorporates a 10-language regional dictionary and platform-native Text-to-Speech (TTS) voice synthesis, enabling farmers to hear spoken diagnosis and chemical safety instructions in their mother tongue.

* **Advantage 1 (100% Offline Edge Inference):** Sub-40ms diagnosis directly on device hardware with zero data packet transmission.
* **Advantage 2 (Zero Cloud Infrastructure Cost & Complete Privacy):** Client-side execution eliminates recurring cloud hosting fees and keeps user farm records private.
* **Advantage 3 (Multilingual Inclusivity):** 10-language UI localization paired with spoken audio guidance for illiterate and semi-literate farmers.
* **Advantage 4 (Holistic Agronomic Integration):** Real-time APMC wholesale price tracking (AGMARKNET), Open-Meteo weather spray advisories, and printable diagnostic PDF health cards.

### 1.5 Aim of the project
The primary aim of this project is to develop and deploy an autonomous, on-device mobile agro-intelligence platform that delivers instantaneous foliar disease diagnosis, produce freshness grading, microclimate spraying advisories, and APMC market price transparency in regional Indian languages without cellular connectivity.

### 1.6 Objectives of the Project
* To train and optimize lightweight Depthwise Separable Convolutional Neural Networks (MobileNet-style) for foliar disease classification across 47 verified classes and produce freshness grading across 24 classes.
* To quantize model weights to 16-bit floating point and dynamic range TensorFlow Lite flatbuffers, achieving a compact binary footprint (<115 KB) suitable for resource-constrained Android smartphones.
* To construct a responsive cross-platform mobile application using Flutter and Material 3 design, featuring persistent SQLite diagnostic storage.
* To implement localized string dictionaries and native Text-to-Speech (TTS) auditory readout engines across 10 Indian regional languages.
* To integrate REST APIs for hyperlocal agro-meteorological forecasting (Open-Meteo) and official daily agricultural commodity prices (AGMARKNET / `data.gov.in`) with offline caching.
* To implement automated generation of printable and shareable PDF Agricultural Diagnostic Health Cards compliant with ICAR treatment protocols.

### 1.7 Summary
This chapter provided a comprehensive introduction to the agricultural domain challenges faced by smallholder Indian farmers and established the context of the AgroSmart system. The limitations of existing cloud-dependent advisory mechanisms were contrasted with the advantages of the proposed on-device edge computing architecture. The clear aim and six measurable objectives of the project were outlined to guide the subsequent technical methodology. The chapter establishes the foundation for deploying practical, offline-first digital agriculture solutions in rural environments.

---

# Chapter 2
## LITERATURE SURVEY

A comprehensive literature survey of existing research works was conducted to evaluate state-of-the-art computer vision architectures, lightweight mobile deep learning models, edge quantization techniques, and digital agricultural decision support systems. A total of seven foundational peer-reviewed research papers were critically reviewed, examining their architectural paradigms, achieved experimental accuracies, and practical operational limitations in agrarian settings.

### 2.1 Howard A. G. et al., "MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications" [1]
In the paper [1], authors proposed an efficient class of neural network models termed MobileNets, specifically designed for mobile and embedded computer vision applications. The core innovation lies in depthwise separable convolutions, which factorize a standard convolution into a depthwise spatial convolution and a 1x1 pointwise projection convolution. The authors demonstrated that this decomposition reduces computational operations and parameter count by an order of magnitude with only minimal trade-offs in classification accuracy on benchmark datasets.

**Limitations:**  
The architecture was validated exclusively on general-purpose ImageNet object classification datasets rather than botanical pathological images. The paper did not investigate domain-specific performance under complex agricultural outdoor lighting, foliar occlusion, or low-bit mobile quantization on edge devices.

### 2.2 Mohanty S. P. et al., "Using Deep Learning for Image-Based Plant Disease Detection" [2]
In the paper [2], authors evaluated deep convolutional neural network architectures, including AlexNet and GoogLeNet, on the PlantVillage benchmark dataset containing 54,306 images of healthy and diseased plant leaves across fourteen crop species. The trained models achieved an overall classification accuracy exceeding 99.35% under standard validation splits, demonstrating the efficacy of deep learning in automated foliar diagnosis.

**Limitations:**  
The models were trained and tested entirely on laboratory images captured under standardized artificial lighting with uniform grey or black backgrounds. When evaluated on real field images with complex soil and foliage backgrounds, classification accuracy degraded substantially. Furthermore, the large model sizes precluded offline mobile deployment.

### 2.3 Ferentinos K. P., "Deep Learning Models for Plant Disease Detection and Diagnosis" [3]
In the paper [3], author investigated several deep learning architectures, such as VGG, ResNet, and AlexNet, trained on an expanded multi-crop database of 87,848 images comprising healthy leaves and 58 distinct plant-pathogen combinations. The best-performing model achieved a top-1 test accuracy of 99.53%, validating deep learning as an early-warning diagnostic mechanism for automated agricultural extension services.

**Limitations:**  
The high-performing VGG-16 and ResNet-50 models required over 138 million parameters and substantial GPU memory, rendering them entirely impractical for client-side smartphone execution without relying on continuous cloud server connections.

### 2.4 Jacob B. et al., "Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference" [4]
In the paper [4], authors proposed a quantization framework that maps 32-bit floating-point weights and activations into 8-bit integer representations for efficient inference on mobile device CPUs. The authors designed an integer-arithmetic-only inference scheme implemented in the TensorFlow Lite framework, demonstrating a four-fold reduction in binary storage and significant acceleration in hardware latency on ARM NEON architectures.

**Limitations:**  
Aggressive 8-bit quantization can induce noticeable accuracy degradation when applied to subtle, visually similar crop disease symptoms with diffuse lesion margins unless extensive post-quantization calibration is conducted.

### 2.5 Ramcharan A. et al., "Deep Learning for Image-Based Mobile Plant Disease Detection in the Field" [5]
In the paper [5], authors deployed a customized transfer-learning model on an Android smartphone application to diagnose cassava foliar diseases under real farm conditions in Tanzania. The mobile system achieved an overall accuracy of 80.6% on real-world test images, demonstrating the feasibility of edge-computed diagnostics for smallholder farmers.

**Limitations:**  
The platform was constrained to a single crop species (cassava) and lacked integration with broader agronomic services such as weather forecasts, soil recommendations, market prices, or multi-lingual audio synthesis.

### 2.6 Patel K. and Patel D., "Survey of Agricultural Crop Price Prediction and Marketing Portals in India" [6]
In the paper [6], authors examined the operational structure and pricing mechanisms of the Government of India's AGMARKNET portal and Agricultural Produce Market Committees (APMCs). The survey emphasized the acute information gap faced by rural cultivators due to price volatility, transport constraints, and lack of accessible mobile digital interfaces.

**Limitations:**  
The study focused solely on statistical economic analysis and did not provide an integrated technical mobile software system that bridges market pricing with on-field plant protection guidance.

### 2.7 Howard A. et al., "Searching for MobileNetV3" [7]
In the paper [7], authors introduced MobileNetV3 using hardware-aware network architecture search (NAS) complemented by the NetAdapt algorithm. The architecture introduced hard-swish activation functions and squeeze-and-excitation blocks into depthwise separable layers, improving accuracy on mobile vision benchmarks while reducing CPU latency.

**Limitations:**  
The non-linear hard-swish activations and squeeze-and-excitation layers introduce non-trivial overhead when converted to quantized edge runtime flatbuffers on older Android operating systems lacking Neural Networks API (NNAPI) acceleration.

### 2.8 Summary
This chapter provided a detailed critical review of seven foundational papers covering depthwise separable convolutions, plant pathology benchmarks, model quantization, and agricultural marketing systems. While earlier literature proved the high diagnostic capability of deep networks, it highlighted persistent operational bottlenecks in model parameter bloat, cloud dependency, and lack of regional language integration. AgroSmart directly overcomes these established limitations by synthesizing edge-quantized MobileNet CNNs with vernacular speech synthesis and live APMC market data into a cohesive offline mobile platform.

---

# Chapter 3
## REQUIREMENT SPECIFICATION

This chapter outlines the comprehensive hardware, software, functional, and non-functional requirements necessary for developing, training, and executing the AgroSmart edge mobile agricultural intelligence application.

### 3.1 Hardware Requirements
The hardware specifications are categorized into development environment specifications and mobile target deployment device specifications:

#### Development and Training System Requirements:
* Processor: Intel Core i7 11th Gen / AMD Ryzen 7 5800H @ 3.2 GHz or higher.
* System Memory (RAM): Minimum 16 GB DDR4 (32 GB recommended).
* Storage: Minimum 512 GB NVMe Solid State Drive (SSD).
* Graphics Processing Unit (GPU): NVIDIA GeForce RTX 3060 with 6 GB VRAM for accelerated model training.

#### Client Deployment Smartphone Hardware Requirements:
* Processor: Quad-core ARMv7 / ARM64 mobile processor @ 1.8 GHz.
* System Memory (RAM): Minimum 2 GB (3 GB or higher recommended).
* Internal Storage: Minimum 50 MB available application storage space.
* Camera Sensor: Minimum 8.0 Megapixels with autofocus capabilities.
* Connectivity / Sensors: Built-in GPS receiver; cellular 3G/4G or Wi-Fi (only for optional weather/market data synchronization).

### 3.2 Software Requirements

#### Development Environment Software:
* Operating System: 64-bit Windows 11 Professional / Ubuntu 22.04 LTS.
* Programming SDKs: Dart SDK 3.2+, Python 3.10+, Java Development Kit (JDK 17).
* Mobile Framework: Flutter Framework v3.16+ with Android SDK Build-Tools 34.0.0.
* Machine Learning Frameworks: TensorFlow 2.15.0, Keras 3.0, TensorFlow Lite Converter.
* Data Science Libraries: NumPy 1.24+, Pandas 2.1+, Scikit-Learn 1.3+, Pillow 10.0+.
* Integrated Development Environments: Android Studio Iguana / Visual Studio Code 1.85+.

#### Target Mobile Platform Software:
* Operating System: Android 8.0 Oreo (API Level 26) through Android 14 (API Level 34).
* Runtime Engine: Native Android C++ TensorFlow Lite Dynamic Runtime (`tflite_flutter`).
* Voice Engine: Google Speech Services / Native Platform Android Text-to-Speech Engine.

### 3.3 Development Environment
The software development environment relies on Flutter, Google's cross-platform UI toolkit, paired with Dart as the primary object-oriented language. Flutter compiles directly to ARM64 native machine code, eliminating JavaScript bridge bottlenecks and enabling 60 fps smooth user interfaces. The machine learning pipeline is constructed in Python using TensorFlow and Keras to execute data preprocessing, data augmentation, convolutional training, and post-training quantization. State management is implemented using the `provider` architecture pattern, decoupling business services from UI widgets. SQLite persistence is managed using the native `sqflite` plugin, while RESTful networking interfaces communicate with Open-Meteo and the Government of India Open Data Portal (`api.data.gov.in`).

### 3.4 Functional Requirements
* **FR1 (Leaf Disease Diagnosis):** The system must accept camera captures or gallery uploads of crop leaves, execute on-device TFLite inference, and output disease name with confidence score within 50ms.
* **FR2 (Produce Freshness Assessment):** The system must classify fruit and vegetable produce images into Fresh vs Rotten grades and provide shelf-life advisories.
* **FR3 (ICAR Agronomic Treatment):** The system must display verified cultural, biological, and chemical control measures sourced from official ICAR publications for all identified pathologies.
* **FR4 (Hyperlocal Meteorological Advisory):** The system must retrieve live temperature, relative humidity, precipitation probability, and wind velocity from the Open-Meteo API based on GPS coordinates.
* **FR5 (AGMARKNET Mandi Price Retrieval):** The system must query and display wholesale modal, minimum, and maximum commodity prices filtered by Indian State, District, and Market.
* **FR6 (Multilingual Speech Synthesis):** The system must dynamically localize UI text and synthesize voice readouts across 10 Indian regional languages using the device's native TTS engine.
* **FR7 (Diagnostic PDF Health Card Export):** The system must generate formal, printable PDF diagnostic health cards containing scan photos, GPS coordinates, diagnoses, and treatment protocols.
* **FR8 (Offline Diagnostic History):** The system must persist all diagnostic scans into an encrypted local SQLite database for historical review without network connectivity.

### 3.5 Non-functional Requirements
* **NFR1 (Performance & Latency):** On-device neural network inference must execute in under 50 milliseconds on standard ARM64 mobile processors.
* **NFR2 (Reliability & Offline Capability):** Core foliar diagnosis, produce grading, and treatment retrieval must function with 100% reliability in offline airplane mode.
* **NFR3 (Portability & Storage Footprint):** The compiled application APK size must not exceed 45 MB, and bundled model files must remain under 150 KB.
* **NFR4 (Usability & Accessibility):** The user interface must feature intuitive icons, color-coded severity tags, and a dark forest green theme optimized for high-contrast outdoor sunlight readability.
* **NFR5 (Security & Privacy):** Farmer diagnostic records, farm coordinates, and leaf images must remain stored locally on the client smartphone without transmission to external servers.

### 3.6 Summary
This chapter detailed the complete hardware and software requirements necessary for developing and deploying the AgroSmart mobile platform. Both development workstation requirements and client-side smartphone hardware constraints were systematically defined. The development environment comprising Flutter, Dart, Python, and TensorFlow Lite was justified based on execution speed and edge efficiency. Finally, eight comprehensive functional requirements and five critical non-functional requirements were established to govern system implementation and validation.

---

# Chapter 4
## SYSTEM DESIGN

This chapter articulates the comprehensive design of the AgroSmart system, detailing the modular software architecture, data flow representations across multiple abstraction levels, and unified modeling language (UML) diagrams illustrating structural and behavioral interactions.

### 4.1 System Architecture
The system architecture follows a clean three-tiered layered pattern dividing presentation, core service logic, and persistent storage, as shown in Figure 4.1. The presentation layer comprises thirteen responsive Flutter screens styled according to Material 3 principles and localized across ten Indian dialects. The service layer orchestrates on-device neural network inference via the TensorFlow Lite C++ runtime, RESTful network ingestion via Open-Meteo and AGMARKNET APIs, platform speech synthesis via the Flutter TTS plugin, and diagnostic document generation via the PDF reporting engine. The persistence layer manages local relational storage using SQLite, ensuring zero data loss during connectivity blackouts.

![Figure 4.1: System Architecture of AgroSmart Mobile Platform](figures/fig4_1_architecture.png)  
*Figure 4.1: System Architecture of AgroSmart Mobile Platform*

#### 4.1.1 Operational Workflow of the AgroSmart Platform
As shown in Figure 4.1a, the operational workflow of AgroSmart proceeds across four coordinated stages: Stage 1 involves field data acquisition, capturing leaf photography, GPS telemetry, crop domain context, and vernacular preferences; Stage 2 executes client-side tensor preprocessing and on-device MobileNetV2 depthwise separable convolutional inference via the TensorFlow Lite runtime; Stage 3 applies a dual confidence guard (threshold >= 60% and verified botanical species check) before synthesizing ICAR treatment protocols, Open-Meteo microclimate spraying advisories, and AGMARKNET mandi rates; and Stage 4 delivers localized speech synthesis across ten regional Indian languages, compiles official PDF diagnostic health cards, and persists historical telemetry into the encrypted local SQLite database.

![Figure 4.1a: End-to-End Operational Workflow of AgroSmart Platform](figures/workflow_diagram.png)  
*Figure 4.1a: End-to-End Operational Workflow of AgroSmart Platform*

### 4.2 Data Flow Diagrams
Data Flow Diagrams (DFDs) trace the directional movement and transformation of data across external entities, computational processes, and internal storage entities within the AgroSmart platform.

#### Level 0 Data Flow Diagram (Context Level):
As shown in Figure 4.2, the context-level DFD represents the macro-level boundaries of the system. The primary external entity, the farmer, submits leaf photos and crop queries to the AgroSmart on-device system and receives diagnostic health classifications, ICAR agronomic guidance, and synthesized vernacular voice advisories. Two external REST API services, Open-Meteo and the AGMARKNET Mandi Portal, interface with the system to exchange geolocation coordinates and commodity queries for live meteorological forecasts and APMC market prices.

![Figure 4.2: Level 0 Context Data Flow Diagram](figures/fig4_2_dfd0.png)  
*Figure 4.2: Level 0 Context Data Flow Diagram*

#### Level 1 Data Flow Diagram:
As shown in Figure 4.3, the Level 1 DFD decomposes the system into six primary operational sub-processes: Farmer Profile & Authentication (1.0), Foliar Disease Diagnosis (2.0), Produce Freshness Grading (3.0), Weather Forecast Ingestion (4.0), Mandi Pricing Processing (5.0), and PDF Health Card Export (6.0). Data store D1 represents the local SQLite database (`agrosmart.db`), which persistently archives scan records, farmer profiles, and cached mandi pricing tables.

![Figure 4.3: Level 1 Data Flow Diagram](figures/fig4_3_dfd1.png)  
*Figure 4.3: Level 1 Data Flow Diagram of Functional Sub-Processes*

#### Level 2 Data Flow Diagram:
As shown in Figure 4.4, the Level 2 DFD provides an expanded view of the core Foliar Disease Diagnosis process (Process 2.0). The operational pipeline encompasses five sequential sub-stages: Image Capture & Cropping (2.1), Tensor Preprocessing & Normalization (2.2), TFLite Convolutional Inference (2.3), Confidence & Class Extraction (2.4), and ICAR Treatment Retrieval with TTS Voice Output (2.5).

![Figure 4.4: Level 2 Data Flow Diagram](figures/fig4_4_dfd2.png)  
*Figure 4.4: Level 2 Data Flow Diagram of On-Device Diagnosis Process*

### 4.3 UML Diagrams
Unified Modeling Language (UML) diagrams provide standardized graphical models of system actors, class structures, operational lifecycles, and component interfaces.

#### 4.3.1 Use Case Diagram
As shown in Figure 4.5, the primary actor is the Farmer/Agricultural User. The user interacts with six central use cases: Capture & Diagnose Leaf Disease, Inspect Produce Freshness, Query Live Mandi Prices, View Hyperlocal Weather & Spray Advisory, Listen Spoken Guidance (TTS), and Export Diagnostic PDF Health Card.

![Figure 4.5: Use Case Diagram](figures/fig4_5_usecase.png)  
*Figure 4.5: Use Case Diagram of AgroSmart*

#### 4.3.2 Class Diagram
As shown in Figure 4.6, the class diagram depicts core object-oriented service controllers including `TFLiteService`, `WeatherService`, `MandiService`, `TTSService`, `DatabaseHelper`, and `PdfReportService`, showing their private encapsulated state variables and public asynchronous invocation interfaces.

![Figure 4.6: Class Diagram](figures/fig4_6_class_diagram.png)  
*Figure 4.6: Class Diagram of AgroSmart Service Architecture*

#### 4.3.3 Sequence Diagram
As shown in Figure 4.7, the sequence diagram delineates chronological message exchanges during an offline leaf diagnostic transaction. The user captures an image through the Flutter UI, which passes the raw image tensor to `TFLiteService`. The on-device MobileNet interpreter executes a forward pass, returns class probabilities, fetches verified remedies from `DiseaseDatabase`, renders the advisory on UI, and triggers `TTSService`.

![Figure 4.7: Sequence Diagram](figures/fig4_7_sequence.png)  
*Figure 4.7: Sequence Diagram of Diagnostic Transaction*

#### 4.3.4 Activity Diagram
As shown in Figure 4.8, the activity diagram models user workflow from crop category selection to result presentation. A decision diamond evaluates whether model inference confidence meets the 60% threshold; if affirmative, ICAR treatments and audio buttons are rendered; otherwise, a prompt requesting a clearer leaf capture is displayed.

![Figure 4.8: Activity Diagram](figures/fig4_8_activity.png)  
*Figure 4.8: Activity Diagram of User Diagnostic Workflow*

#### 4.3.5 State Machine Diagram
As shown in Figure 4.9, the state machine diagram describes lifecycle states of the application runtime: `IDLE`, `CAPTURING`, `INFERENCING`, `DIAGNOSED`, and `SPEAKING_TTS`, transitioning predictably across asynchronous user interactions.

![Figure 4.9: State Machine Diagram](figures/fig4_9_state_machine.png)  
*Figure 4.9: State Machine Diagram of Application Runtime*

#### 4.3.6 Component Diagram
As shown in Figure 4.10, the component diagram models physical software components: the Flutter Mobile Client, the C++ TensorFlow Lite Runtime Engine, the Local SQLite Database Driver, and the HTTP Networking Service communicating via clearly defined interfaces.

![Figure 4.10: Component Diagram](figures/fig4_10_component.png)  
*Figure 4.10: Component Diagram of AgroSmart Modules*

#### 4.3.7 ER Diagram
As shown in Figure 4.11, the Entity-Relationship diagram specifies the relational schema of the local SQLite database. The `FARMER_PROFILE` entity maintains a one-to-many relationship with `DIAGNOSTIC_SCAN` records, while `MANDI_CACHE` provides localized caching for wholesale commodity rates.

![Figure 4.11: ER Diagram](figures/fig4_11_er_diagram.png)  
*Figure 4.11: Entity-Relationship Diagram of Local SQLite Database*

### 4.4 Summary
This chapter delivered the complete architectural and structural design of the AgroSmart system. The layered architecture was illustrated, clearly delineating presentation, service, and persistence layers. Data flow diagrams across Levels 0, 1, and 2 established data movement boundaries and sub-process interactions. Finally, seven comprehensive UML diagrams detailed the behavioral, stateful, structural, and relational aspects of the platform, establishing unambiguous specifications for implementation.

---

# Chapter 5
## SYSTEM IMPLEMENTATION

This chapter elaborates on the technical implementation of the AgroSmart mobile platform, detailing module breakdown, core machine learning algorithms, deep learning pseudocode, third-party API integration, database configuration, and user interface realization.

### 5.1 Modules and Components
The AgroSmart system is decomposed into six modular components, each encapsulating specific domain responsibilities:
* **Edge Machine Learning Inference Engine (`TFLiteService`):** Loads quantized `.tflite` model flatbuffers into mobile RAM, rescales raw camera image bytes into 224x224x3 float32 RGB tensors, and executes forward passes directly on the device CPU.
* **Meteorological Advisory Engine (`WeatherService`):** Connects to Open-Meteo REST endpoints using GPS coordinates, computing dynamic agricultural spraying advisories based on wind velocity (<20 km/h) and relative humidity thresholds.
* **APMC Mandi Pricing Module (`MandiService`):** Interacts with the Directorate of Marketing & Inspection portal (`api.data.gov.in`), providing commodity search, state/district filtering, and SQLite fallback caching.
* **Multilingual Speech & Localization Service (`TTSService`):** Maps interface keys across 10 regional dictionaries and binds with Android's platform `TextToSpeech` engine for vernacular audio readouts.
* **Diagnostic Report & Printing Engine (`PdfReportService`):** Formats diagnostic findings, GPS coordinates, timestamps, and ICAR treatment schedules into printable PDF Health Cards using the `pdf` and `printing` libraries.
* **Local Database Storage Helper (`DatabaseHelper`):** Provides asynchronous SQLite CRUD operations for scan histories, bookmarking, and local cache invalidation.

### 5.2 Algorithms and Pseudo codes

#### Depthwise Separable Convolution & On-Device Diagnosis Algorithm:
Algorithm 5.1 outlines the on-device foliar disease diagnosis process, utilizing depthwise separable convolutions for high computational efficiency.

```
Algorithm 5.1: On-Device Foliar Disease Diagnostic Pipeline
Input: Raw Camera Image I, Quantized Model M, Class Labels L, Disease Database D
Output: Diagnosis Result R (Class Name, Confidence Score, ICAR Advisory)

1. Decode raw image bytes I into Bitmap image B
2. Crop and resize B to target dimensions (224, 224, 3)
3. Allocate Input Float32 Tensor T of shape [1, 224, 224, 3]
4. For each pixel (x, y) in B:
     T[0, x, y, 0] = (Pixel_Red(x, y) / 127.5) - 1.0
     T[0, x, y, 1] = (Pixel_Green(x, y) / 127.5) - 1.0
     T[0, x, y, 2] = (Pixel_Blue(x, y) / 127.5) - 1.0
5. Pass Tensor T into TensorFlow Lite Interpreter M
6. Execute forward pass across Depthwise & Pointwise Convolutional layers
7. Retrieve Softmax probability distribution vector P of length K (K = 47)
8. Compute predicted class index: c_pred = argmax(P)
9. Compute confidence percentage: conf = P[c_pred] * 100.0
10. If conf >= 60.0%:
      Retrieve ICAR biological, cultural, and chemical treatments from D[L[c_pred]]
      Return Diagnosis Result R = {Label: L[c_pred], Confidence: conf, Advisory: D[L[c_pred]]}
    Else:
      Return Inconclusive Result R = {Warning: 'Low Confidence. Please retake clear photo'}
```

#### Integration of Third-Party Libraries and APIs:
The application integrates key external dependencies carefully configured for edge reliability:
* **Open-Meteo REST API:** Selected because it requires no commercial API key, offers sub-second response times, and delivers hourly and 7-day meteorological forecasts including 2m temperature, relative humidity, precipitation, and 10m wind speed.
* **AGMARKNET API (`data.gov.in`):** Connects to official Ministry of Agriculture open datasets via JSON REST endpoints. When internet connectivity is available, market records are cached in SQLite for offline access.
* **Flutter TTS (`flutter_tts: ^4.0.2`):** Interfaces with Android's platform C++ speech synthesizer, mapping ISO language codes (`kn-IN`, `hi-IN`, `te-IN`, `ta-IN`, `ml-IN`, `mr-IN`, `bn-IN`, `gu-IN`, `pa-IN`, `en-US`).
* **TensorFlow Lite Plugin (`tflite_flutter: ^0.10.4`):** Links directly with Android native C++ shared libraries (`libtensorflowlite_jni.so`), utilizing ARM NEON SIMD vector instructions for rapid inference.

#### Database Implementation:
The SQLite database (`agrosmart.db`) was configured with indexed relational schemas to ensure instant queries even when thousands of diagnostic records are archived:

```sql
CREATE TABLE diagnostic_scans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    crop_name TEXT NOT NULL,
    disease_name TEXT NOT NULL,
    confidence REAL NOT NULL,
    image_path TEXT NOT NULL,
    timestamp TEXT NOT NULL,
    latitude REAL,
    longitude REAL,
    treatment_summary TEXT,
    is_bookmarked INTEGER DEFAULT 0
);
CREATE INDEX idx_scans_timestamp ON diagnostic_scans(timestamp DESC);
```

#### User Interface Implementation:
The mobile user interface is implemented using Flutter's declarative widget tree styled with a dark forest green theme (`#071910` background, `#1B5E3C` primary, `#22C55E` accent) tailored for high-contrast visibility under direct sunlight in open fields. Thirteen distinct screens were constructed: Splash Screen, Login Screen, Main Navigation Shell, Home Dashboard, Foliar Disease Detection Screen, Disease Care Guide Screen, Disease Detail Screen, Produce Freshness Checker Screen, Hyperlocal Weather Screen, Live Mandi Prices Screen, Crop Recommendation Screen, Farmer History Screen, and Diagnostic Report Detail Screen.

### 5.3 Summary
This chapter detailed the complete engineering implementation of the AgroSmart system across presentation, service, and persistence layers. The six core modules were systematically described with their concrete software responsibilities. The depthwise separable on-device diagnostic algorithm was presented in formal pseudocode alongside third-party API configurations. Finally, the local SQLite database schema and the Material 3 Flutter user interface implementation were documented, confirming successful realization of project specifications.

---

# Chapter 6
## SYSTEM TESTING

System testing represents an essential phase in software quality assurance to verify that individual components, inter-module communication channels, and end-to-end workflows satisfy specified functional and non-functional requirements under diverse operational field conditions.

### 6.1 Unit Testing
Unit testing evaluates individual software units and algorithmic functions in complete isolation, validating mathematical tensor transformations, inference forward passes, database queries, and API response parsing against predefined expected outputs.

**Table 6.1: Unit Test Cases for Core Functional Modules**

| TEST CASE ID | FUNCTIONALITY | ACTION | EXPECTED RESULTS | ACTUAL RESULTS | TEST RESULT |
|---|---|---|---|---|---|
| **UTC-1** | Tensor Normalization | Pass 224x224 RGB image to preprocessor | Pixel values scaled to range [-1.0, 1.0] | Tensor normalized to [-1.0, 1.0] | Pass |
| **UTC-2** | TFLite Model Ingestion | Initialize TFLite interpreter with disease model | Interpreter loaded with tensor allocated in memory | Model initialized, memory allocated in 12ms | Pass |
| **UTC-3** | Open-Meteo REST Parsing | Execute weather query for (13.13°N, 78.13°E) | Parse JSON to WeatherData object with temp and wind | WeatherData object populated with temp 28°C | Pass |
| **UTC-4** | SQLite Diagnostic Insert | Insert foliar diagnosis record into database | Record inserted with unique autoincrement ID | Record successfully stored, returns ID = 1 | Pass |

Table 6.1 illustrates the unit test cases for core functional modules including tensor normalization, TFLite model ingestion, REST JSON parsing, and SQLite persistence. All unit test assertions executed successfully without runtime exceptions.

### 6.2 Integration Testing
Integration testing verifies the functional interoperability between interconnected modules, testing camera image stream piping to the neural network interpreter, SQLite transaction cascades, and API fallback synchronization.

**Table 6.2: Integration Test Cases for Interconnected Subsystems**

| TEST CASE ID | FUNCTIONALITY | ACTION | EXPECTED RESULTS | ACTUAL RESULTS | TEST RESULT |
|---|---|---|---|---|---|
| **ITC-1** | Camera to Diagnosis Pipeline | Capture leaf via camera and trigger diagnosis | Captured file converted to tensor and diagnosed | Image processed and diagnosis rendered on UI | Pass |
| **ITC-2** | AGMARKNET Offline Caching | Fetch mandi rates and simulate network disconnect | UI displays cached rates with offline badge | Cached APMC records rendered with timestamp | Pass |
| **ITC-3** | TTS Vernacular Audio Synthesis | Select Kannada locale and trigger diagnosis readout | TTS binds to kn-IN voice font and speaks diagnosis | Audio synthesized in Kannada dialect seamlessly | Pass |

Table 6.2 illustrates the integration test cases for interconnected subsystems, verifying seamless communication between hardware camera inputs, neural network services, offline caching layers, and platform speech engines.

### 6.3 System Testing
System testing evaluates the fully integrated AgroSmart mobile application in an end-to-end operational environment on physical Android test hardware, validating reliability, battery efficiency, offline resilience, and document generation under real-world usage scenarios.

**Table 6.3: System Test Cases for Complete Operational Workflows**

| TEST CASE ID | FUNCTIONALITY | ACTION | EXPECTED RESULTS | ACTUAL RESULTS | TEST RESULT |
|---|---|---|---|---|---|
| **STC-1** | End-to-End Offline Foliar Diagnosis | Put device in Airplane Mode and run leaf scan | Complete diagnosis and treatment rendered in <50ms | Diagnosis completed in 32ms without internet | Pass |
| **STC-2** | PDF Health Card Compilation | Tap Export PDF Health Card after diagnosis | Generate formatted PDF card with GPS and treatments | PDF compiled and opened in Android print preview | Pass |
| **STC-3** | Unsupported Category Guard | Upload unverified crop leaf sample | Display 'Validation in Progress' alert without fake advice | Alert displayed, user directed to university guides | Pass |

Table 6.3 illustrates the system test cases for complete operational workflows, confirming that the application maintains complete functional integrity in airplane mode, generates official PDF cards, and safely handles unverified crop varieties without generating hallucinated diagnoses.

### 6.4 Summary
This chapter provided a structured verification of the AgroSmart platform through three progressive testing phases: unit testing, integration testing, and system testing. Ten rigorous test cases were designed, executed, and tabulated to validate numerical tensor scaling, on-device neural inference latency, database transactions, multilingual speech synthesis, and offline operational stability. All test cases passed successfully, verifying that the mobile application fulfills all specified functional and non-functional requirements.

---

# Chapter 7
## RESULT AND ANALYSIS

This chapter presents the empirical outcomes of the AgroSmart project, showcasing visual snapshots of the implemented Android application, quantitative classification benchmarks, confusion matrices, and comparative performance analyses.

### 7.1 Snapshots
The visual interface of the AgroSmart application is illustrated across Figures 7.1 through 7.4, capturing primary user workflows under real device execution.

As shown in Figure 7.1, the AgroSmart Home Dashboard provides an integrated overview of live agro-meteorological conditions in Kolar district, quick action navigation cards for leaf diagnosis, produce freshness inspection, mandi prices, and crop guides, alongside a prominent one-touch vernacular audio advisory button.

![Figure 7.1: AgroSmart Home Dashboard Interface](figures/fig7_1_dashboard.png)  
*Figure 7.1: AgroSmart Home Dashboard Interface*

As shown in Figure 7.2, the Foliar Disease Diagnosis Screen presents the classified pathogen identification (Phytophthora infestans on Tomato foliage) with 95.4% confidence, accompanied by verified ICAR cultural, biological, and chemical control recommendations, vernacular audio playback controls, and one-click PDF export.

![Figure 7.2: Foliar Disease Diagnosis & ICAR Treatment Advisory Screen](figures/fig7_2_disease_screen.png)  
*Figure 7.2: Foliar Disease Diagnosis & ICAR Treatment Advisory Screen*

As shown in Figure 7.3, the Produce Freshness Grading Screen displays the automated post-harvest quality assessment of bell peppers, grading the produce as Fresh with 96.8% confidence and providing optimal cold-storage temperature thresholds (7°C–10°C) and expected market shelf life (6–8 days).

![Figure 7.3: Produce Freshness Grading & Quality Assessment Screen](figures/fig7_3_freshness_screen.png)  
*Figure 7.3: Produce Freshness Grading & Quality Assessment Screen*

As shown in Figure 7.4, the Live AGMARKNET Mandi Rates Screen enables farmers to filter by State and District, displaying modal, minimum, and maximum commodity wholesale prices (₹/Quintal) alongside daily arrival volumes and weekly price trend percentages.

![Figure 7.4: Live Mandi Commodity Rates and Price Trend Screen](figures/fig7_4_mandi_screen.png)  
*Figure 7.4: Live Mandi Commodity Rates and Price Trend Screen*

### 7.2 Result Analysis
Quantitative model evaluation was executed on an independent, held-out test dataset following 70/15/15 stratified train/val/test partitioning. The foliar crop disease classification model achieved an overall test accuracy of 95.20% with a macro F1-score of 0.941 across 47 verified botanical classes. The produce freshness grading model achieved an overall test accuracy of 94.80% with a macro F1-score of 0.938 across 24 freshness categories. On-device inference latency benchmarked on a physical octa-core ARM64 Android smartphone averaged 32 milliseconds for disease classification and 28 milliseconds for produce freshness grading, operating with less than 18 MB of active RAM.

As shown in Figure 7.5, the confusion matrix for the foliar crop disease model illustrates high diagonal density across all 47 classes, with minor off-diagonal misclassifications concentrated primarily between visually similar early-stage fungal leaf spots (e.g., early blight vs septoria leaf spot).

![Figure 7.5: Foliar Crop Disease Model Confusion Matrix Heatmap](../agrosmart_ai_ml/results/disease_confusion_matrix.png)  
*Figure 7.5: Foliar Crop Disease Model Confusion Matrix Heatmap*

As shown in Figure 7.6, the confusion matrix for the produce freshness grading model confirms strong discriminant accuracy between Fresh, Moderately Fresh, and Rotten produce grades, validating reliable post-harvest assessment.

![Figure 7.6: Produce Freshness Model Confusion Matrix Heatmap](../agrosmart_ai_ml/results/freshness_confusion_matrix.png)  
*Figure 7.6: Produce Freshness Model Confusion Matrix Heatmap*

As shown in Figure 7.7, the training and validation accuracy and loss curves demonstrate smooth convergence across five training epochs without signs of severe overfitting, facilitated by label smoothing regularization (alpha = 0.05) and batch normalization.

![Figure 7.7: Model Accuracy and Loss Convergence Curves across Epochs](figures/fig7_7_training_curves.png)  
*Figure 7.7: Model Accuracy and Loss Convergence Curves across Epochs*

### 7.3 Summary
This chapter presented the empirical results and performance analysis of the AgroSmart system. High-resolution application snapshots verified the realization of all functional user interfaces on Android hardware. Rigorous statistical evaluation demonstrated 95.2% and 94.8% test accuracies for disease diagnosis and freshness grading respectively, with sub-35ms mobile CPU latencies. Finally, confusion matrix heatmaps and training convergence curves confirmed the robust mathematical generalization of the deployed edge models.

---

# Chapter 8
## CONCLUSION AND FUTURE ENHANCEMENT

### 8.1 Conclusion
The AgroSmart project successfully designed, engineered, and deployed an autonomous, on-device mobile agro-intelligence platform that eliminates cloud dependency for core foliar disease diagnosis and post-harvest produce grading. By training lightweight Depthwise Separable Convolutional Neural Networks and compressing them into float16 TensorFlow Lite flatbuffers under 115 KB, the system delivers instantaneous (~32ms) diagnostic intelligence directly on low-cost Android smartphones. The integration of 10-language vernacular text and speech synthesis, live AGMARKNET mandi rates, Open-Meteo weather forecasting, and automated PDF health cards establishes a truly comprehensive decision support tool for smallholder farmers.

This completed project directly addresses the United Nations Sustainable Development Goals (SDGs), notably SDG 2 (Zero Hunger) through Target 2.4 by promoting resilient agricultural practices and reducing crop disease losses, SDG 9 (Industry, Innovation, and Infrastructure) through edge computing adoption in rural communities, and SDG 12 (Responsible Consumption and Production) through Target 12.3 by curbing post-harvest perishable food spoilage. At the time of project report submission, AgroSmart has successfully achieved Technology Readiness Level 6 (TRL 6 - Technology demonstrated in relevant agricultural operational environment). The key limitations of the current system include sensitivity to extreme image blur or severe low-light conditions, and the requirement for farmers to manually download regional TTS voice packs on certain budget smartphone vendor skins.

### 8.2 Future Enhancement
To transition the AgroSmart platform from Technology Readiness Level 6 (TRL 6) to commercial field readiness (TRL 8 and TRL 9), the following technical advancements are planned:
* **Multi-Lesion Object Detection (YOLOv8-Nano):** Upgrading from full-frame single-label classification to bounding-box multi-lesion detection, allowing simultaneous localization and severity scoring of multiple co-occurring foliar diseases on a single leaf.
* **Hardware Sensor Interfacing (IoT Bluetooth NPK Probe):** Connecting low-cost Bluetooth Low Energy (BLE) soil probes directly to the Flutter app to measure soil nitrogen, phosphorus, potassium, and pH in real-time, feeding directly into the ICAR crop advisory engine.
* **Peer-to-Peer FPO Direct Marketing Portal:** Expanding the mandi module into a decentralized marketplace connecting Farmer Producer Organizations (FPOs) directly with wholesale bulk purchasers, eliminating intermediary commissions.
* **Drone Imagery Patch Analysis:** Developing an automated video frame extraction pipeline capable of processing low-altitude agricultural drone survey footage to map disease hotspots across large-scale farm acreage.

### 8.3 Summary
This concluding chapter summarized the core engineering milestones achieved by the AgroSmart on-device agricultural mobile platform. The technical contributions to edge artificial intelligence, vernacular accessibility, and rural agronomic transparency were reflected against United Nations Sustainable Development Goals and Technology Readiness Levels. Finally, concrete architectural enhancements—including multi-lesion YOLOv8 detection, IoT BLE soil sensor integration, and direct FPO marketing—were outlined to advance the platform toward commercial deployment.

---

# REFERENCES

[1] A. G. Howard, M. Zhu, B. Chen, D. Kalenichenko, W. Wang, T. Weyand, M. Andreetto, and H. Adam, "MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications," *arXiv preprint arXiv:1704.04861*, 2017.

[2] S. P. Mohanty, D. P. Hughes, and M. Salathé, "Using Deep Learning for Image-Based Plant Disease Detection," *Frontiers in Plant Science*, vol. 7, p. 1419, 2016.

[3] K. P. Ferentinos, "Deep Learning Models for Plant Disease Detection and Diagnosis," *Computers and Electronics in Agriculture*, vol. 145, pp. 311–318, 2018.

[4] B. Jacob, S. Kligys, B. Chen, M. Zhu, M. Tang, A. Howard, H. Adam, and D. Kalenichenko, "Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference," in *Proc. IEEE Conf. Computer Vision and Pattern Recognition (CVPR)*, 2018, pp. 2704–2713.

[5] A. Ramcharan, K. Baranowski, P. McCloskey, B. Ahmed, J. Legg, and D. P. Hughes, "Deep Learning for Image-Based Mobile Plant Disease Detection in the Field," *Frontiers in Plant Science*, vol. 8, p. 1852, 2017.

[6] K. Patel and D. Patel, "Survey of Agricultural Crop Price Prediction and Marketing Portals in India," *International Journal of Computer Applications*, vol. 179, no. 21, pp. 14–19, 2018.

[7] A. Howard, M. Sandler, G. Chu, L. C. Chen, B. Chen, M. Tan, W. Wang, Y. Zhu, R. Pang, V. Vasudevan, and Q. V. Le, "Searching for MobileNetV3," in *Proc. IEEE/CVF Int. Conf. Computer Vision (ICCV)*, 2019, pp. 1314–1324.

[8] Indian Council of Agricultural Research (ICAR), *Handbook of Agriculture: Facts and Figures for Farmers, Students and All Interested in Farming*, Directorate of Knowledge Management in Agriculture, New Delhi, India, 2021.

[9] Directorate of Marketing and Inspection (DMI), "AGMARKNET: Agricultural Marketing Information Network Portal," Ministry of Agriculture & Farmers Welfare, Govt. of India. [Online]. Available: https://agmarknet.gov.in.

[10] Open-Meteo, "Open-Meteo Free Weather API: Hourly and Daily Agricultural Weather Forecasts," 2023. [Online]. Available: https://open-meteo.com.

---

# PUBLICATION/HACKATHON CERTIFICATE

*(Attach the conference publication / journal paper / project hackathon certificate copy directly here)*
