# 🎨 Çizim Botu / Drawing Bot

Ekran görüntüsünden seçilen bir resmi, Paint gibi harici çizim programlarında otomatik olarak çizen bir makro bot.

## 🚀 Özellikler

- 📷 Ekrandan resim seçimi
- 🎯 Hedef çizim alanı belirleme
- 🎨 K-Means ile akıllı renk analizi (4-128 renk)
- ⚡ Ayarlanabilir çizim hızı
- 🌐 Türkçe / İngilizce dil desteği
- ⏹️ ESC tuşu ile anında durdurma

## 📦 Kurulum

### Gereksinimler

- Python 3.8+
- Anaconda (önerilen)

### Paket Kurulumu

```bash
pip install -r requirements.txt
```

## 🎮 Kullanım

1. **CizimBotu.bat** dosyasına çift tıklayın
2. **📷 Resmi Seç** → Çizmek istediğiniz alanı seçin
3. **🎯 Alanı Seç** → Paint'te çizim yapılacak alanı seçin
4. **🔍 Analiz Et** → Renkleri analiz edin
5. Renk listesinden bir renge **çift tıklayın** veya **🎨 Çiz** butonuna basın
6. 3 saniye içinde Paint'e geçin ve fırça aracını seçin

## ⚙️ Ayarlar

| Ayar  | Açıklama                     |
| ----- | ---------------------------- |
| Hız   | Çizim hızı (0-200ms gecikme) |
| Boyut | Resim boyutu (30-300px)      |
| Renk  | Renk sayısı (4-128)          |

## ⚠️ Önemli Notlar

- Çizim sırasında **ESC** tuşuna basarak durdurabilirsiniz
- Fareyi ekranın köşesine götürürseniz güvenlik için durur
- Her renk için Paint'te ilgili rengi seçmeyi unutmayın

## 📁 Dosyalar

```
📂 çizim bot/
├── 🐍 main.py          # Ana uygulama
├── 🖼️ logo.png         # Uygulama logosu
├── 🚀 CizimBotu.bat    # Başlatıcı
├── 📄 requirements.txt # Bağımlılıklar
└── 📖 README.md        # Bu dosya
```

## 🔧 Sorun Giderme

**Python bulunamadı hatası:**

- Anaconda kurulu olduğundan emin olun
- `CizimBotu.bat` dosyasındaki Python yolunu kontrol edin

**Çizim çok yavaş:**

- Hız ayarını 0'a düşürün
- Boyut ayarını küçültün

---

Made with ❤️

---

# 🇬🇧 English

A macro bot that automatically draws a selected image from a screenshot in external drawing programs like MS Paint.

## 🚀 Features

- 📷 Image selection from screen
- 🎯 Target drawing area selection
- 🎨 Smart color analysis with K-Means (4-128 colors)
- ⚡ Adjustable drawing speed
- 🌐 Turkish / English language support
- ⏹️ Instant stop with ESC key

## 📦 Installation

### Requirements

- Python 3.8+
- Anaconda (recommended)

### Package Installation

```bash
pip install -r requirements.txt
```

## 🎮 Usage

1. Double-click **CizimBotu.bat**
2. **📷 Select Image** → Select the area you want to draw
3. **🎯 Select Area** → Select the drawing area in Paint
4. **🔍 Analyze** → Analyze the colors
5. **Double-click** a color from the list or press **🎨 Draw**
6. Switch to Paint within 3 seconds and select the brush tool

## ⚙️ Settings

| Setting | Description                   |
| ------- | ----------------------------- |
| Speed   | Drawing speed (0-200ms delay) |
| Size    | Image size (30-300px)         |
| Colors  | Number of colors (4-128)      |

## ⚠️ Important Notes

- Press **ESC** to stop drawing at any time
- Moving mouse to screen corner will stop for safety
- Don't forget to select the matching color in Paint for each color

## 🔧 Troubleshooting

**Python not found error:**

- Make sure Anaconda is installed
- Check the Python path in `CizimBotu.bat`

**Drawing too slow:**

- Set speed to 0
- Reduce image size
