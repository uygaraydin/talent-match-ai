# 📝 CV vs İş İlanı Değerlendirme Projesi

Bu proje, bir adayın CV'sini belirli bir iş ilanına karşı değerlendiren ve uygunluk analizi yapan bir yapay zeka uygulamasıdır.

## 🎯 Proje Amacı

Proje, iş arayan adayların CV'lerini belirli bir iş ilanına karşı değerlendirerek:
- Adayın pozisyona uygunluk puanını (10 üzerinden) hesaplar
- Adayın güçlü yönlerini belirler
- Adayın eksik veya geliştirilmesi gereken yönlerini tespit eder
- Genel bir değerlendirme özeti sunar

## 🛠️ Kullanılan Teknolojiler

- Python (Ana programlama dili)
- LangChain (Yapay zeka işlemleri ve prompt yönetimi)
- OpenAI (CV ve iş ilanı analizi)
- ScrapIn.Io (LinkedIn iş ilanlarını otomatik çekme)
- PDFPlumberLoader (CV'lerin PDF'den metne dönüştürülmesi)
- Pydantic (Veri modelleme ve doğrulama)

## 📋 Gereksinimler

1. Python kurulumu
2. OpenAI API anahtarı
3. LangChain API anahtarı
4. ScrapIn.Io API anahtarı

## 🔄 Veri İşleme Fonksiyonları

### CV İşleme (`func/cv.py`)
- PDF formatındaki CV'leri metne dönüştürür
- Türkçe karakterleri koruyarak metni temizler
- Metni analiz için uygun formata getirir

### LinkedIn İş İlanı Çekme (`func/linkedin.py`)
- LinkedIn iş ilanlarını otomatik olarak çeker
- İş başlığı, şirket adı, iş tanımı ve deneyim seviyesi bilgilerini toplar
- ScrapIn.Io API'si üzerinden veri çekme işlemini gerçekleştirir

## 📊 Veri Modelleri

### CV Değerlendirme Modeli (`models/output_parser.py`)
- Değerlendirme sonuçlarını yapılandırılmış formatta tutar
- İçerir:
  - Uygunluk skoru (0-10 arası)
  - Güçlü yönler listesi
  - Zayıf yönler listesi
  - Genel değerlendirme özeti
- Pydantic ile veri doğrulama ve dönüştürme işlemlerini yönetir

## ⚡ Değerlendirme Zinciri

### CV Değerlendirme Zinciri (`chain/chain.py`)
- CV ve iş ilanı verilerini birleştirir
- GPT-4 modelini kullanarak değerlendirme yapar
- Değerlendirme süreci:
  1. CV ve iş ilanı metinlerini hazırlar
  2. İşe alım uzmanı rolünde GPT-4'ü kullanır
  3. Detaylı analiz ve puanlama yapar
  4. Sonuçları yapılandırılmış formatta döndürür
- Tüm değerlendirmeler Türkçe olarak yapılır 