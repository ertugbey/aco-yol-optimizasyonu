# Çevre Bakanlığı Su Numunesi Toplama Rota Optimizasyonu

## Proje Açıklaması

Bu proje, Çevre Bakanlığı'na ait birimlerin Ankara'daki 10 farklı göletten su numunesi toplaması için en kısa rotayı bulmak amacıyla geliştirilmiştir. **Karınca Kolonisi Optimizasyonu (ACO)** algoritması kullanılarak, zaman kısıtlı numune toplama işlemi için optimal rota hesaplanmaktadır.

## Proje Özellikleri

- **Google Maps API** entegrasyonu ile gerçek sürüş mesafeleri
- **Karınca Kolonisi Optimizasyonu (ACO)** algoritması
- **Streamlit** ile interaktif web arayüzü
- Harita üzerinde rota görselleştirmesi
- İterasyonlara göre yakınsama grafiği
- Kullanıcı dostu parametre ayarlama

## Hedef Göletler

Proje, Ankara'daki aşağıdaki 10 göleti kapsamaktadır:

1. Eymir Gölü
2. Mogan Gölü
3. Kurtboğazı Barajı
4. Çubuk Barajı
5. Kesikköprü Barajı
6. Hirfanlı Barajı
7. Sarıyar Barajı
8. Bayındır Barajı
9. Asartepe Barajı
10. Çamlıdere Barajı

## Kurulum

### Gereksinimler

- Python 3.8 veya üzeri
- Google Maps API anahtarı

### Adımlar

1. **Repository'yi klonlayın:**
   ```bash
   git clone https://github.com/ertugbey/aco_ilac_rutasi.git
   cd aco_ilac_rutasi
   ```

2. **Gerekli paketleri yükleyin:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Google Maps API anahtarınızı ekleyin:**
   
   `.streamlit/secrets.toml` dosyasını oluşturun ve aşağıdaki içeriği ekleyin:
   ```toml
   GOOGLE_MAPS_API_KEY = "your_api_key_here"
   ```
   
   Veya `.env` dosyası oluşturun:
   ```
   GOOGLE_MAPS_API_KEY=your_api_key_here
   ```

4. **Uygulamayı çalıştırın:**
   ```bash
   streamlit run main.py
   ```

## Proje Yapısı

```
aco_ilac_rutasi/
├── main.py                 # Streamlit ana uygulama dosyası
├── config.py              # ACO parametre ayarları
├── requirements.txt       # Gerekli kütüphaneler
├── .env                   # API anahtarı (opsiyonel)
├── .gitignore            # Git ignore dosyası
├── README.md             # Proje dokümantasyonu
├── data/
│   └── coordinates.py    # Gölet koordinat verileri
├── core/
│   ├── haversine.py      # Haversine mesafe hesaplama
│   ├── matrix_utils.py   # Mesafe matrisi hesaplama
│   └── ant_algorithm.py  # ACO algoritması implementasyonu
├── visual/
│   └── plotting.py      # Görselleştirme fonksiyonları
└── .streamlit/
    └── secrets.toml      # Streamlit API anahtarı
```

## Kullanım

1. Streamlit uygulamasını başlattıktan sonra tarayıcınızda otomatik olarak açılacaktır.

2. **Sol taraftaki sidebar'dan** ACO algoritması parametrelerini ayarlayabilirsiniz:
   - Karınca Sayısı
   - İterasyon Sayısı
   - Alpha (α) - Feromon önemi
   - Beta (β) - Mesafe önemi
   - Buharlaşma Oranı

3. **"Algoritmayı Çalıştır"** butonuna tıklayın.

4. Sonuçlar:
   - En kısa rota ve toplam mesafe
   - Harita üzerinde görselleştirilmiş rota
   - İterasyonlara göre yakınsama grafiği
   - Detaylı istatistikler

## ACO Algoritması

Karınca Kolonisi Optimizasyonu, doğadaki karıncaların yiyecek arama davranışından esinlenen bir meta-sezgisel optimizasyon algoritmasıdır.

### Algoritma Adımları:

1. **Başlangıç:** Her kenar için başlangıç feromon değeri atanır.
2. **Çözüm Oluşturma:** Her karınca, olasılıksal olarak bir sonraki şehri seçer.
3. **Değerlendirme:** Her karıncanın bulduğu yolun toplam mesafesi hesaplanır.
4. **Feromon Güncelleme:** Daha kısa yollar üzerinde daha fazla feromon bırakılır.
5. **Buharlaşma:** Feromonlar zamanla buharlaşır.
6. **Tekrar:** Belirtilen iterasyon sayısı kadar tekrarlanır.

### Parametreler:

- **α (Alpha):** Feromon izinin önemini belirler. Yüksek değer, karıncaların daha önce ziyaret edilen yolları tercih etmesini sağlar.
- **β (Beta):** Mesafenin önemini belirler. Yüksek değer, karıncaların daha kısa yolları tercih etmesini sağlar.
- **Buharlaşma Oranı:** Feromonun ne kadar hızlı kaybolacağını belirler. Yüksek değer, daha hızlı keşif sağlar.

## Güvenlik

- Google Maps API anahtarı `.streamlit/secrets.toml` veya `.env` dosyasında saklanmalıdır.
- Bu dosyalar `.gitignore` içinde olduğu için GitHub'a yüklenmeyecektir.
- **ÖNEMLİ:** Gerçek API anahtarınızı asla repository'ye commit etmeyin!

## Sonuçlar

Uygulama şu bilgileri sağlar:

- En kısa rota ve toplam mesafe
- Harita üzerinde görselleştirilmiş rota
- İterasyonlara göre algoritma yakınsama grafiği
- Detaylı istatistikler (iyileşme yüzdesi, ziyaret edilen gölet sayısı vb.)

## Geliştirici Bilgileri

- **Ad:** Mehmet Ertuğ TOMBUL
- **Öğrenci No:** 2112721045
- **GitHub:** [https://github.com/ertugbey](https://github.com/ertugbey)

## Lisans

Bu proje eğitim amaçlı geliştirilmiştir.

## Teşekkürler

- Google Maps API
- Streamlit
- Folium ve Plotly kütüphaneleri

---



