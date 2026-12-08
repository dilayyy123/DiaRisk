# Sunum notları

## 1 dakikalık özet
"Kullanıcının yaş, boy, kilo, sağlık geçmişi ve alışkanlıklarından diyabet/prediyabet riskini
tahmin eden bir web uygulaması. Kaggle'daki BRFSS 2015 verisiyle üç model karşılaştırıldı,
AUC değeri en yüksek olan kullanıldı. Telefondan Tailscale ile erişiliyor."

## Gösterim sırası
1. Risk testi: örnek bir kişi gir.
2. Etkenler ve öneriler.
3. "Veri ve Model" sayfası.
4. Telefondan aynı site.

## Gelebilecek sorular
- Model nasıl öğreniyor? Cevaplar ile diyabet durumu arasındaki ilişkiyi eğitim verisinden çıkarıyor.
- Neden %80 / %20? %80 ile eğitip, hiç görmediği %20 ile sınıyoruz.
- AUC nedir? Rastgele bir diyabetliye, diyabetli olmayandan daha yüksek risk verme olasılığı. 0.5 yazı tura, 1 kusursuz.
- Neden sadece doğruluğa bakmadınız? Diyabetliler azınlıkta; herkese "yok" diyen model de yüksek doğruluk alır.
- BMI nasıl hesaplanıyor? Kilo / boy (metre) karesi.
- Sınırları? 2015 ABD anketi, kişinin kendi beyanı, Türkiye'ye uyarlanmadı, teşhis koymaz.
- Etken listesi neden-sonuç mu? Hayır, sadece modelde bir cevap değişince tahminin ne olduğunu gösterir.
