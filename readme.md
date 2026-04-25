# Sosyal Medya Reklam Etkileşimi Sınıflandırması

Bu proje, sosyal medya kullanıcılarının yaş ve tahmini gelir düzeylerini analiz ederek, bir reklamla etkileşime girip girmeyeceklerini (satın alma davranışı) tahmin etmek amacıyla geliştirilmiştir. Proje, veri bilimi ve makine öğrenmesi yöntemlerinin pazarlama stratejilerini optimize etmede nasıl kullanılacağını göstermektedir.

---

## 🎯 Proje Tanımı
Günümüz dijital pazarlama dünyasında, bütçelerin en doğru hedef kitleye yönlendirilmesi kritik öneme sahiptir. Bu çalışma, kullanıcı verilerini analiz ederek satın alma olasılığı yüksek olan kitleyi belirleyen bir **Sınıflandırma (Classification)** modelini içerir.

## ⚙️ Teknik Yaklaşım
* **Algoritma:** Destek Vektör Makineleri (**SVC**) kullanılmıştır.
* **Kernel:** Verideki karmaşık ve doğrusal olmayan desenleri yakalamak için **RBF** (Radial Basis Function) çekirdeği tercih edilmiştir.
* **Veri Hazırlama:** `StandardScaler` kullanılarak yaş ve maaş verileri ölçeklendirilmiş ve modelin başarısı maksimize edilmiştir.
* **Performans:** Model, %93 oranında **Genel Doğruluk (Accuracy)** ile çalışmaktadır.

## 📂 İçerik
* `dataset/`: Projede kullanılan veri setleri.
* `notebooks/`: Analiz ve model eğitimini içeren Jupyter Notebook dosyaları.
* `model/`: Eğitilmiş modelin çıktıları.

## 🚀 Kurulum
Projeyi yerel ortamınızda çalıştırmak için gerekli kütüphaneleri yükleyin:

```bash
pip install pandas numpy scikit-learn matplotlib seaborn
```

---
**👨‍💻 Geliştirici: Serdar ÖNAL** | İnşaat Mühendisi | Yapay Zeka & Veri Bilimi Uygulayıcısı  
*Bu çalışma, derin öğrenme yetkinliklerini geliştirmek amacıyla tasarlanmış bir pratik projesidir.*
""")