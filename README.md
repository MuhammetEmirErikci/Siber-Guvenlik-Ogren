# 🛡️ Siber Güvenlik Öğren

## ⬇️ İndir

**[SiberGuvenlikOgren.exe — Windows 10/11 (64 bit)](https://github.com/MuhammetEmirErikci/Siber-Guvenlik-Ogren/releases/latest/download/SiberGuvenlikOgren.exe)**

Kurulum gerekmez. İndir, çift tıkla, uygulama kendi penceresinde açılır.
İlerlemen bilgisayarında saklanır, hiçbir yere gönderilmez.

Tarayıcıda denemek için: **https://MuhammetEmirErikci.github.io/Siber-Guvenlik-Ogren/**

## Nedir?

Siber güvenliğe sıfırdan başlamak isteyenler için hazırlanmış, Türkçe, ücretsiz ve tek dosyalık interaktif öğrenme platformu.

## Neler var?

- 🎓 **Eğitim modülleri**: temel konular, modül sonu testleri ve ilerleme takibi
- 🧪 **Laboratuvarlar**: uygulamalı alıştırmalar
- 🛠️ **Uygulamalı araçlar**: kriptografi laboratuvarı ve terminal simülatörü
- 📚 **Siber güvenlik sözlüğü**, güvenlik kontrol listesi ve kariyer yol haritası
- 🚩 **CTF laboratuvarı** ve hata defteri
- 🏆 **Final sınavı ve başarı sertifikası**
- 💾 İlerlemen tarayıcıda ve masaüstü uygulamasında cihazında kaydedilir

## Masaüstü uygulaması

Uygulama, aynı arayüzü bir masaüstü penceresinde açar. Arayüz dosyası exe'nin içine gömülüdür, yanında başka dosya gerekmez. Dış bağlantılar (BTK Akademi, video listeleri) varsayılan tarayıcıda açılır.

- Sarmalayıcı: [pywebview](https://pywebview.flowrl.com/) (Windows'ta WebView2 kullanır, Windows 11 ve güncel Windows 10'da hazırdır)
- Derleme: [PyInstaller](https://pyinstaller.org/)
- İkon: proje için üretildi (`app/assets/icon.ico`)
- Tüm araçlar ücretsiz ve açık kaynaktır; ücretli lisans gerekmez.

## Kaynaktan çalıştırma

Yalnızca HTML dosyası yeterlidir:

```bash
git clone https://github.com/MuhammetEmirErikci/Siber-Guvenlik-Ogren.git
```

Sonra `SiberGüvenlikÖğren.html` dosyasını tarayıcıda aç. Başka bir şey gerekmez.

Masaüstü sürümü kaynaktan çalıştırmak için:

```bash
cd Siber-Guvenlik-Ogren/app
python -m pip install -r requirements.txt
python siberguvenlik.py
```

Kendi exe'ni derlemek için (Windows):

```bash
cd app
pyinstaller SiberGuvenlikOgren.spec --noconfirm --clean
```

Çıktı: `app/dist/SiberGuvenlikOgren.exe`

`v*` etiketi (ör. `v1.0`) ile push yapıldığında GitHub Actions exe'yi Windows'ta derler ve Releases'e yükler.

## Proje yapısı

```
SiberGüvenlikÖğren.html     # uygulamanın tamamı (arayüz + içerik)
index.html                  # GitHub Pages giriş sayfası (indirme butonu)
app/siberguvenlik.py        # masaüstü sarmalayıcı
app/SiberGuvenlikOgren.spec # PyInstaller ayarları
app/assets/                 # ikon dosyaları
```

## Etik kullanım

Buradaki bilgiler, araçlar ve simülasyonlar yalnızca eğitim ve savunma amaçlıdır. Öğrendiklerini yalnızca kendine ait sistemlerde, kendi laboratuvarında veya yazılı izin aldığın hedeflerde uygula.

---

Geliştirici: **Muhammet Emir Erikci**
