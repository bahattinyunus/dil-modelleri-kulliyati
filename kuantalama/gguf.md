# 🛠️ GGUF Kuantalama ve llama.cpp Rehberi

**GGUF (GPT-Generated Unified Format)**, `llama.cpp` projesinin liderliğinde geliştirilen, büyük dil modellerinin (LLM) yerel donanımlarda (özellikle CPU, GPU ve Apple Silicon) yüksek verimlilikle çalıştırılmasını sağlayan tek dosyalı bir arşiv ve model biçimidir.

---

## 🌟 GGUF Formatının Avantajları

1.  **Tek Dosya Tasarımı:** Model ağırlıkları, konfigürasyon dosyaları, tokenizer ve meta veriler tek bir `.gguf` dosyasında paketlenir.
2.  **CPU/GPU Hibrit Yükleme (Offloading):** VRAM sınırına takılmamak için modelin katmanlarının bir kısmı GPU'ya (VRAM), kalan kısmı ise sistem belleğine (RAM) yüklenerek CPU üzerinde çalıştırılabilir.
3.  **Hızlı Yükleme (mmap):** Dosya işletim sistemi tarafından doğrudan bellek haritasına (memory map) alındığı için saniyeler içinde yüklenir ve açılır.
4.  **Geniş Donanım Desteği:** Apple Metal (Mac M1/M2/M3), NVIDIA CUDA, AMD ROCm ve saf x86/ARM CPU'lar üzerinde optimize çalışır.

---

## 📊 Kuantalama Seviyeleri (Quantization Methods)

Modeller genellikle FP16 hassasiyetinde eğitilir (parametre başına 2 byte). GGUF bu değerleri daha düşük bitlere indirgeyerek boyut ve bellek tüketimini azaltır.

| Kuantalama Tipi | Açıklama | Kalite Kaybı (Perplexity) | Boyut Kazancı | Kullanım Önerisi |
| :--- | :--- | :--- | :--- | :--- |
| **FP16** | Kuantalama yok, orijinal hassasiyet. | Sıfır | %0 | Sınırsız VRAM/RAM durumunda. |
| **Q8_0** | 8-bit standart kuantalama. | Çok Düşük (İhmal edilebilir) | ~%50 | Yüksek doğruluk isteyen, VRAM'i yeterli sistemler. |
| **Q5_K_M** | 5-bit hibrit kuantalama (K-Means). | Çok Düşük | ~%68 | Hız ve kalitenin optimum dengesi. |
| **Q4_K_M** | 4-bit hibrit kuantalama. | Düşük (Hafif kayıp) | ~%73 | **[Önerilen]** Genel yerel kullanım standartı. |
| **IQ3_XS** | 3-bit gelişmiş kuantalama. | Orta-Yüksek | ~%80 | Çok sınırlı bellek (Örn: 8GB RAM'li Mac veya mobil). |

---

## 🚀 Adım Adım `llama.cpp` ile Kuantalama (GGUF Yapımı)

Hugging Face üzerindeki FP16/BF16 bir modeli GGUF formatına dönüştürüp kuantalamak için şu adımlar izlenir:

### 1. llama.cpp Deposunu Klonlama ve Derleme
```bash
git clone https://github.com/ggerganov/llama.cpp
cd llama.cpp
# Windows + CUDA için derleme (CMake ile):
cmake -B build -GGuidance -DGGML_CUDA=ON
cmake --build build --config Release
```

### 2. Bağımlılıkları Yükleme
```bash
pip install -r requirements.txt
```

### 3. Modeli GGUF FP16 Formatına Dönüştürme
Hugging Face'den indirdiğiniz model klasörünü GGUF formatına dönüştürün:
```bash
python convert_hf_to_gguf.py --outfile model-fp16.gguf /path/to/huggingface/model/
```

### 4. GGUF Dosyasını Kuantalama (Örn: Q4_K_M)
Dönüştürülen FP16 dosyasını sıkıştırarak kuantalayın:
```bash
# Windows derlemesinde executable build/bin/Release/llama-quantize altındadır
./build/bin/Release/llama-quantize model-fp16.gguf model-q4_k_m.gguf Q4_K_M
```

Artık elinizde yerel olarak çok hızlı çalışan ve az yer kaplayan `model-q4_k_m.gguf` dosyanız hazır!
