# 🩺 DiaRisk – Yapay Zekâ Destekli Diyabet Risk Analiz Sistemi

**DiaRisk**, kullanıcıların kişisel sağlık bilgilerini ve yaşam tarzı alışkanlıklarını değerlendirerek makine öğrenmesi destekli diyabet risk tahmini gerçekleştiren web tabanlı bir sağlık analiz uygulamasıdır.

Projenin temel amacı, bireylerin sağlık göstergelerinden yararlanarak diyabet açısından taşıdıkları olası riskleri anlamalarına yardımcı olmak, risk faktörlerini görselleştirmek ve koruyucu sağlık bilincini desteklemektir.

Kullanıcılar boy, kilo, yaş, tansiyon, kolesterol, fiziksel aktivite ve beslenme alışkanlıkları gibi bilgileri sisteme girerek kendilerine özel bir risk analizi alabilirler.

---

## 📌 Proje Hakkında

Diyabet, erken fark edilmesi ve düzenli takip edilmesi gereken önemli sağlık sorunlarından biridir.

DiaRisk, sağlık göstergelerini makine öğrenmesi algoritmalarıyla değerlendirerek kullanıcıya tahmini bir diyabet risk skoru sunmayı hedefler.

Sistem üç temel aşamadan oluşmaktadır:

1. **Veri Toplama:** Kullanıcının sağlık ve yaşam tarzı bilgileri alınır.
2. **Makine Öğrenmesi:** Girilen bilgiler önceden eğitilmiş modele aktarılır.
3. **Risk Analizi:** Tahmin sonucu, BMI değeri, etkili risk faktörleri ve kişiselleştirilmiş öneriler kullanıcıya sunulur.

## ✨ Temel Özellikler

### 1. Kullanıcı Sağlık Bilgileri

Kullanıcıdan aşağıdaki bilgiler alınır:

| Parametre | Açıklama |
|---|---|
| Yaş | Kullanıcının yaşı |
| Boy | Santimetre cinsinden boy |
| Kilo | Kilogram cinsinden ağırlık |
| Yüksek Tansiyon | Hipertansiyon geçmişi |
| Yüksek Kolesterol | Kolesterol durumu |
| Sigara Kullanımı | Sigara kullanım geçmişi |
| İnme Geçmişi | Daha önce inme yaşanıp yaşanmadığı |
| Kalp Hastalığı | Kalp hastalığı veya kalp krizi geçmişi |
| Fiziksel Aktivite | Düzenli fiziksel aktivite durumu |
| Meyve Tüketimi | Meyve tüketim alışkanlığı |
| Sebze Tüketimi | Sebze tüketim alışkanlığı |
| Alkol Tüketimi | Yoğun alkol tüketimi durumu |
| Yürüme Güçlüğü | Hareket kabiliyeti |
| Genel Sağlık | Kullanıcının kendi sağlık değerlendirmesi |
| Cinsiyet | Kullanıcı tarafından belirtilen cinsiyet |

### 2. BMI – Vücut Kitle İndeksi

Kullanıcının boy ve kilo bilgileri üzerinden otomatik BMI hesaplaması yapılır.

Kullanılan formül:

BMI = Kilo (kg) / Boy (m)²

Hesaplanan BMI değeri makine öğrenmesi modeline ek bir özellik olarak aktarılır.

### 3. Yapay Zekâ Destekli Risk Tahmini

Kullanıcının girdiği bilgiler, önceden eğitilmiş makine öğrenmesi modeline aktarılır.

Model, elde edilen verileri değerlendirerek diyabet sınıfına ait tahmin olasılığını hesaplar.

Sonuç kullanıcıya yüzde (%) cinsinden gösterilir.

### 4. Risk Faktörlerinin Analizi

Sistem yalnızca bir tahmin sonucu sunmakla kalmaz.

Kullanıcının sağlık bilgilerini tek tek değerlendirerek hangi değişkenlerin model tahminini etkilediğini analiz eder.

Örneğin:
- Yüksek tansiyon
- Yüksek kolesterol
- Fazla kilo
- Fiziksel aktivite eksikliği
- Beslenme alışkanlıkları
- Kalp hastalığı geçmişi

Bu değişkenlerin model çıktısına etkisi karşılaştırmalı olarak hesaplanır.

### 5. Kişiselleştirilmiş Öneriler

Analiz sonucunda kullanıcının girdiği bilgilere göre öneriler oluşturulur.

Örnek öneriler:
- Fiziksel aktivitenin artırılması.
- Sebze ve meyve tüketiminin desteklenmesi.
- Kilo yönetimi için uzman desteği alınması.
- Tansiyon ve kolesterol değerlerinin takip edilmesi.
- Açlık kan şekeri ve HbA1c testleri için doktora danışılması.

### 6. Veri Analizi ve İstatistikler

Uygulamada ayrıca model eğitim sürecinden elde edilen istatistiklerin ve analiz sonuçlarının görüntülenebildiği ayrı bir analiz sayfası bulunmaktadır.

---

<img width="725" height="876" alt="Ekran görüntüsü 2026-12-09 002028" src="https://github.com/user-attachments/assets/061dff0b-7d60-4ed1-83b9-986682fd0bd3" />
<img width="706" height="902" alt="Ekran görüntüsü 2026-12-09 002124" src="https://github.com/user-attachments/assets/9ae67a53-5cf3-425d-8ff2-7d2a0779bef3" />
<img width="707" height="862" alt="Ekran görüntüsü 2026-12-09 002222" src="https://github.com/user-attachments/assets/6b67ddd8-64f1-47c4-aebf-aa4c0ce178b9" />
<img width="1307" height="857" alt="Ekran görüntüsü 2026-12-09 002253" src="https://github.com/user-attachments/assets/92f0bfa3-5a54-4e3e-bfc3-a6ebc5e47300" />
<img width="702" height="737" alt="Ekran görüntüsü 2026-12-09 002323" src="https://github.com/user-attachments/assets/35763eb1-45d3-4a66-98de-1906c8fcc978" />
<img width="706" height="690" alt="Ekran görüntüsü 2026-12-09 002401" src="https://github.com/user-attachments/assets/30bfb15f-2075-4249-a56a-0ae45ea29526" />
<img width="710" height="662" alt="Ekran görüntüsü 2026-12-09 002424" src="https://github.com/user-attachments/assets/cbdacdc8-721a-4802-8552-5dce22323d07" />

## 🛠️ Kullanılan Teknolojiler

| Teknoloji | Kullanım Amacı |
|---|---|
| Python | Backend ve makine öğrenmesi işlemleri |
| Flask | Web uygulaması ve API altyapısı |
| Pandas | Veri işleme ve düzenleme |
| Joblib | Eğitilmiş modelin kaydedilmesi ve yüklenmesi |
| HTML5 | Web arayüzü |
| CSS3 | Tasarım ve görsel düzen |
| JavaScript | Dinamik kullanıcı etkileşimleri |
| Machine Learning | Diyabet risk tahmini |
| Git & GitHub | Versiyon kontrolü ve proje yönetimi |

---

## 🧠 Makine Öğrenmesi Süreci

DiaRisk projesinde makine öğrenmesi yaklaşımı kullanılarak sağlık göstergeleri üzerinden sınıflandırma tabanlı tahmin yapılmaktadır.

### Modelin çalışma mantığı

**1. Veri Setinin Hazırlanması**

Diyabet ve sağlık göstergeleriyle ilgili veri seti eğitim sürecinde kullanılır.

**2. Veri İşleme**

Modelin ihtiyaç duyduğu değişkenler düzenlenerek eğitim için uygun formata getirilir.

**3. Model Eğitimi**

`train.py` dosyası üzerinden makine öğrenmesi eğitim süreci yürütülür.

**4. Modelin Kaydedilmesi**

Eğitilen model `model.joblib` dosyasında saklanır.

**5. Tahmin İşlemi**

Flask uygulaması, kullanıcıdan aldığı verileri kaydedilmiş modele aktarır.

Modelin `predict_proba()` metodu aracılığıyla diyabet sınıfına ait tahmin olasılığı elde edilir.

**6. Sonuçların Sunulması**

Tahmin sonucu, risk faktörleri ve öneriler kullanıcı arayüzüne aktarılır.

---

## 🏗️ Proje Mimarisi

Proje, frontend ve backend bileşenlerinin birlikte çalıştığı web tabanlı bir mimariye sahiptir.

```text
                 D I A R I S K
                      |
          +-----------+-----------+
          |                       |
       FRONTEND                 BACKEND
          |                       |
     HTML / CSS               Python
     JavaScript                 Flask
          |                       |
          +-----------+-----------+
                      |
                Veri İşleme
                      |
                   Pandas
                      |
              Makine Öğrenmesi
                      |
                 model.joblib
                      |
               Risk Tahmini
                      |
          +-----------+-----------+
          |           |           |
       Risk Skoru  BMI Analizi  Öneriler
          |           |           |
          +-----------+-----------+
                      |
                Kullanıcı Ekranı
```

### Proje Dosya Yapısı

```text
DiaRisk/
│
├── app.py
│
├── train.py
│
├── model.joblib
│
├── requirements.txt
│
├── baslat.bat
│
├── SUNUM_NOTLARI.md
│
├── .gitignore
│
├── static/
│   ├── app.js
│   └── style.css
│
└── templates/
    ├── index.html
    └── analiz.html
```

**Dosyaların görevleri:**

- `app.py`: Flask uygulaması, kullanıcı istekleri, BMI hesaplama ve tahmin işlemleri.
- `train.py`: Makine öğrenmesi modelinin eğitim süreci.
- `model.joblib`: Eğitilmiş model ve modelle ilişkili analiz verileri.
- `requirements.txt`: Projenin Python bağımlılıkları.
- `baslat.bat`: Uygulamanın Windows ortamında başlatılması.
- `static/`: CSS ve JavaScript dosyaları.
- `templates/`: HTML sayfaları.
- `SUNUM_NOTLARI.md`: Proje sunumuna yönelik notlar.

---

## 🚀 Kurulum ve Çalıştırma

Projeyi bilgisayarınızda çalıştırmak için aşağıdaki adımları takip edebilirsiniz.

### Gereksinimler

- Python 3.10 veya üzeri
- Git
- Visual Studio Code (önerilir)

### 1. Projeyi GitHub üzerinden indirin

```bash
git clone https://github.com/dilayyy123/DiaRisk.git
```

### 2. Proje klasörüne girin

```bash
cd DiaRisk
```

### 3. Sanal ortam oluşturun

```bash
python -m venv .venv
```

### 4. Sanal ortamı etkinleştirin

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Gerekli kütüphaneleri yükleyin

```bash
pip install -r requirements.txt
```

### 6. Uygulamayı başlatın

```bash
python app.py
```

Alternatif olarak Windows kullanıcıları proje içerisindeki `baslat.bat` dosyasını çalıştırabilir.

Model dosyası bulunmadığında bu dosya otomatik olarak eğitim sürecini başlatacak şekilde yapılandırılmıştır.

### 7. Uygulamaya erişin

Tarayıcınızdan aşağıdaki adresi açın:

```text
http://localhost:8000
```

---

## 🔌 API Kullanımı

Projenin tahmin işlemleri Flask üzerinden oluşturulan API aracılığıyla gerçekleştirilir.

**Endpoint:**

```http
POST /predict
```

**Gönderilen veri örneği:**

```json
{
    "age": 25,
    "height": 175,
    "weight": 80,
    "HighBP": 0,
    "HighChol": 0,
    "Smoker": 0,
    "Stroke": 0,
    "HeartDiseaseorAttack": 0,
    "PhysActivity": 1,
    "Fruits": 1,
    "Veggies": 1,
    "HvyAlcoholConsump": 0,
    "DiffWalk": 0,
    "Sex": 1,
    "GenHlth": 2
}
```

**İşlem sonucunda döndürülen bilgiler:**

- Diyabet tahmin yüzdesi.
- Genel veri seti ortalaması.
- BMI değeri.
- Risk faktörleri.
- Kişiselleştirilmiş öneriler.

---

## 🔐 Veri Güvenliği ve Gizlilik

Proje kapsamında kullanıcıdan sağlık bilgileri alınmaktadır.

Bu nedenle:

- Kullanıcıların gerçek kişisel sağlık verileri izinsiz paylaşılmamalıdır.
- Hassas bilgiler herkese açık depolarda tutulmamalıdır.









