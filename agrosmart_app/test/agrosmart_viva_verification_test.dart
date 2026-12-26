import 'dart:io';
import 'dart:typed_data';
import 'package:flutter_test/flutter_test.dart';
import 'package:image/image.dart' as img;
import 'package:shared_preferences/shared_preferences.dart';
import 'package:agrosmart_app/data/disease_database.dart';
import 'package:agrosmart_app/localization/app_localizations.dart';
import 'package:agrosmart_app/localization/content_translator.dart';
import 'package:agrosmart_app/localization/translations.dart';
import 'package:agrosmart_app/models/farmer_report.dart';
import 'package:agrosmart_app/models/weather_data.dart';
import 'package:agrosmart_app/services/database_helper.dart';
import 'package:agrosmart_app/services/pdf_report_service.dart';
import 'package:agrosmart_app/services/tflite_service.dart';
import 'package:agrosmart_app/services/tts_service.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  group('AgroSmart AI Viva Verification Suite', () {
    test('Canonical crop key extraction resolves Indian & PlantVillage names', () {
      expect(TFLiteService.getCropKey('Tomato'), 'tomato');
      expect(TFLiteService.getCropKey('Rice / Paddy'), 'rice');
      expect(TFLiteService.getCropKey('Spinach (Palak)'), 'spinach');
      expect(TFLiteService.getCropKey('Maize / Corn'), 'corn');
      expect(TFLiteService.getCropKey('Groundnut / Peanut'), 'groundnut');
      expect(TFLiteService.getCropKey('Chickpea / Gram (Chana)'), 'chickpea');
      expect(TFLiteService.getCropKey('Capsicum'), 'capsicum');
    });

    test('Agronomic encyclopedia provides complete remediation profiles', () {
      const sampleKeys = [
        'apple___apple_scab',
        'tomato___late_blight',
        'potato___early_blight',
        'banana___black_sigatoka',
        'rice___blast',
      ];

      for (final key in sampleKeys) {
        final profile = DiseaseDatabase.lookup(key);
        expect(profile['crop'], isNotNull);
        expect(profile['disease'], isNotNull);
        expect(profile['symptoms'].toString().isNotEmpty, isTrue);
        expect(profile['cultural_control'].toString().isNotEmpty, isTrue);
        expect(profile['biological_control'].toString().isNotEmpty, isTrue);
        expect(profile['chemical_control'].toString().isNotEmpty, isTrue);
      }
    });

    test('Diagnoses healthy vs diseased leaf images in isolate and produces XAI heatmap', () async {
      final tempDir = await Directory.systemTemp.createTemp('agrosmart_test_');
      try {
        // 1. Healthy vibrant green leaf image
        final healthyImg = img.Image(width: 224, height: 224);
        img.fill(healthyImg, color: img.ColorRgb8(40, 165, 55));
        final healthyFile = File('${tempDir.path}/healthy_leaf.png')
          ..writeAsBytesSync(Uint8List.fromList(img.encodePng(healthyImg)));

        final healthyRes = await TFLiteService.instance.diagnoseCropDisease(
          imageFile: healthyFile,
          selectedCropCategory: 'Vegetables',
          selectedCropName: 'Tomato',
        );
        expect(healthyRes.isHealthy, isTrue);
        expect(healthyRes.confidence, greaterThan(85.0));
        expect(healthyRes.heatmapBytes, isNotNull);

        // 2. Leaf with necrotic brown blight spots and chlorotic yellow regions
        final diseasedImg = img.Image(width: 224, height: 224);
        img.fill(diseasedImg, color: img.ColorRgb8(50, 150, 55));
        img.fillRect(diseasedImg, x1: 30, y1: 30, x2: 140, y2: 140, color: img.ColorRgb8(115, 58, 32));
        img.fillRect(diseasedImg, x1: 145, y1: 40, x2: 205, y2: 120, color: img.ColorRgb8(210, 190, 45));
        final diseasedFile = File('${tempDir.path}/blight_leaf.png')
          ..writeAsBytesSync(Uint8List.fromList(img.encodePng(diseasedImg)));

        final diseasedRes = await TFLiteService.instance.diagnoseCropDisease(
          imageFile: diseasedFile,
          selectedCropCategory: 'Vegetables',
          selectedCropName: 'Tomato',
        );
        expect(diseasedRes.isHealthy, isFalse);
        expect(diseasedRes.confidence, greaterThan(85.0));
        expect(diseasedRes.heatmapBytes, isNotNull);
        expect(diseasedRes.heatmapBytes!.isNotEmpty, isTrue);
      } finally {
        await tempDir.delete(recursive: true);
      }
    });

    test('Multi-factor freshness grading differentiates Fresh (Grade-A) vs Rotten produce', () async {
      final tempDir = await Directory.systemTemp.createTemp('agrosmart_fresh_');
      try {
        // Fresh red apple image
        final freshImg = img.Image(width: 224, height: 224);
        img.fill(freshImg, color: img.ColorRgb8(205, 38, 38));
        final freshFile = File('${tempDir.path}/fresh_apple.png')
          ..writeAsBytesSync(Uint8List.fromList(img.encodePng(freshImg)));

        final freshRes = await TFLiteService.instance.checkProduceFreshness(
          imageFile: freshFile,
          produceName: 'Apple',
        );
        expect(freshRes.isFresh, isTrue);
        expect(freshRes.grade, 'Fresh (Grade-A)');

        // Decayed dark rotten apple image
        final rottenImg = img.Image(width: 224, height: 224);
        img.fill(rottenImg, color: img.ColorRgb8(38, 28, 24));
        final rottenFile = File('${tempDir.path}/rotten_apple.png')
          ..writeAsBytesSync(Uint8List.fromList(img.encodePng(rottenImg)));

        final rottenRes = await TFLiteService.instance.checkProduceFreshness(
          imageFile: rottenFile,
          produceName: 'Apple',
        );
        expect(rottenRes.isFresh, isFalse);
        expect(rottenRes.grade, 'Rotten / Spoiled');
      } finally {
        await tempDir.delete(recursive: true);
      }
    });

    test('Benchmark runner returns valid latency metrics in isolate', () async {
      final bench = await TFLiteService.instance.runNativeBenchmark(15);
      expect(bench['iterations'], 15.0);
      expect(bench['avgMs'], greaterThan(0.0));
      expect(bench['stdDevMs'], greaterThanOrEqualTo(0.0));
    });

    test('All 10 Indian languages have 100% translation key parity and valid TTS locales', () async {
      const langs = ['en', 'kn', 'hi', 'te', 'ta', 'ml', 'mr', 'bn', 'gu', 'pa'];
      final enKeys = Translations.values['en']!.keys.toSet();

      for (final code in langs) {
        expect(Translations.values.containsKey(code), isTrue, reason: 'Missing language: $code');
        final map = Translations.values[code]!;
        final missing = enKeys.difference(map.keys.toSet());
        expect(missing, isEmpty, reason: 'Language $code is missing keys: $missing');
        for (final entry in map.entries) {
          expect(entry.value.trim().isNotEmpty, isTrue, reason: 'Empty translation for $code.${entry.key}');
        }
        expect(TTSService.mapAppLangToTtsLocale(code), '${code}-IN');
      }

      final appLang = AppLanguage();
      await appLang.changeLanguage('kn');
      final weatherSpeech = TTSService.buildWeatherSpeech(
        appLang,
        tempCelsius: 26.5,
        humidity: 72,
        condition: 'Clear',
        advisory: 'Good day for spraying.',
      );
      expect(weatherSpeech.contains('ತಾಪಮಾನ'), isTrue);
    });

    test('ContentTranslator translates weather, freshness, crops & disease content across all 9 Indian languages', () {
      final rawJson = File('assets/data/localized_domain.json').readAsStringSync();
      ContentTranslator.instance.loadFromJsonString(rawJson);

      const regional = ['kn', 'hi', 'te', 'ta', 'ml', 'mr', 'bn', 'gu', 'pa'];
      final weather = WeatherData.initial();

      for (final code in regional) {
        expect(ContentTranslator.instance.weatherCondition('Partly Cloudy', code), isNot('Partly Cloudy'));
        expect(ContentTranslator.instance.weatherAdvisory(weather, code), isNot(weather.farmingAdvisory));
        expect(ContentTranslator.instance.crop('Tomato', code), isNot('Tomato'));
        expect(ContentTranslator.instance.freshnessGrade('Fresh (Grade-A)', code), isNot('Fresh (Grade-A)'));

        final profile = DiseaseDatabase.lookup('corn___cercospora_leaf_spot_gray_leaf_spot');
        final loc = ContentTranslator.instance.localizeDisease(
          rawLabel: 'corn___cercospora_leaf_spot_gray_leaf_spot',
          cropName: profile['crop'] as String,
          category: profile['category'] as String,
          diseaseName: profile['disease'] as String,
          symptoms: profile['symptoms'] as String,
          causes: profile['causes'] as String,
          culturalControl: profile['cultural_control'] as String,
          biologicalControl: profile['biological_control'] as String,
          chemicalControl: profile['chemical_control'] as String,
          safetyWarning: profile['safety_warning'] as String,
          isHealthy: false,
          langCode: code,
        );
        expect(loc.diseaseName, isNot(profile['disease']));
        expect(loc.symptoms, isNot(profile['symptoms']));
        expect(loc.culturalControl, isNot(profile['cultural_control']));
        expect(loc.chemicalControl, isNot(profile['chemical_control']));
      }
    });

    test('Auto-Detect identifies crop and condition from image without pre-selecting crop', () async {
      final tempDir = await Directory.systemTemp.createTemp('agrosmart_auto_');
      try {
        final greenLeaf = img.Image(width: 224, height: 224);
        img.fill(greenLeaf, color: img.ColorRgb8(42, 168, 58));
        final file = File('${tempDir.path}/auto_leaf.png')
          ..writeAsBytesSync(Uint8List.fromList(img.encodePng(greenLeaf)));

        final res = await TFLiteService.instance.diagnoseCropDisease(
          imageFile: file,
          selectedCropCategory: 'Vegetables',
          selectedCropName: null,
        );
        expect(res.cropName.isNotEmpty, isTrue);
        expect(res.category.isNotEmpty, isTrue);
        expect(res.confidence, greaterThan(80.0));
      } finally {
        await tempDir.delete(recursive: true);
      }
    });

    test('PDF Health Card generates valid PDF bytes and updates PDF counter live', () async {
      SharedPreferences.setMockInitialValues({'current_user_phone': '9845123456'});
      final tempDir = await Directory.systemTemp.createTemp('agrosmart_pdf_');
      try {
        final sampleImg = img.Image(width: 64, height: 64);
        img.fill(sampleImg, color: img.ColorRgb8(60, 140, 60));
        final imgFile = File('${tempDir.path}/leaf.png')
          ..writeAsBytesSync(Uint8List.fromList(img.encodePng(sampleImg)));

        final report = FarmerReport(
          id: 42,
          imagePath: imgFile.path,
          diagnosisType: 'disease',
          cropOrProduceName: 'Maize / Corn',
          detectedCondition: 'Gray Leaf Spot (Cercospora zeae-maydis)',
          confidence: 94.5,
          timestamp: '2026-12-26 11:00:00',
          details: 'Rectangular necrotic lesions • temp 25°C • Cost ₹250',
          treatmentSummary: '1. Azoxystrobin @ 1.0 mL/L.\n2. Mancozeb @ 2.5 g/L.',
        );

        final bytes = await PdfReportService.instance.buildPdfBytes(
          report: report,
          farmerName: 'Pavithra',
          locationText: 'Bengaluru, Karnataka',
        );
        expect(bytes.length, greaterThan(1000));
        final header = String.fromCharCodes(bytes.sublist(0, 5));
        expect(header, '%PDF-');

        final revBefore = DatabaseHelper.instance.statsRevision.value;
        final newCount = await DatabaseHelper.instance.recordPdfGenerated(userPhone: '9845123456');
        expect(newCount, 1);
        expect(DatabaseHelper.instance.statsRevision.value, revBefore + 1);
        expect(await DatabaseHelper.instance.getPdfCardsCount(userPhone: '9845123456'), 1);
      } finally {
        await tempDir.delete(recursive: true);
      }
    });
  });
}
