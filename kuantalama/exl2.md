# ⚡ EXL2 (ExLlamaV2) Kuantalama ve Optimizasyon Rehberi

**EXL2 (ExLlamaV2)**, yerel tüketici sınıfı GPU'larda (özellikle NVIDIA RTX 3090, 4090 vb.) büyük dil modellerini (LLM) çalıştırmak için geliştirilmiş, yüksek performanslı ve esnek bit değerli bir kuantalama formatıdır. `ExLlamaV2` çıkarım motorunun yerel formatıdır.

---

## 🌟 EXL2 Formatının Avantajları

1.  **Değişken Bit Desteği (Fractional Bitrates):** Sabit 4-bit veya 8-bit sınırlamalarının aksine; **2.2, 3.0, 3.5, 4.0, 5.0, 6.0 ve 8.0** gibi ara bit değerlerinde kuantalama yapılabilir. Bu sayede model, mevcut VRAM kapasitesine milimetrik olarak sığdırılabilir.
2.  **Katman Bazlı Hassasiyet Dağıtımı:** EXL2, modelin kritik katmanlarını (örneğin dikkat mekanizmasındaki önemli ağırlıkları) daha yüksek bit değerinde (örn. 5-bit) tutarken, daha az önemli katmanları daha düşük bit değerinde (örn. 3-bit) kuantalar. Böylece hedeflenen ortalama bit değerinde maksimum kalite korunur.
3.  **Ekstrem Hız (Tokens/Second):** GGUF formatından farklı olarak CPU offloading desteklemez; tamamen GPU için tasarlanmıştır. Özel yazılmış CUDA çekirdekleri sayesinde, vLLM ve llama.cpp'ye kıyasla yerel NVIDIA GPU'larda **2 katına varan çıkarım hızı** (token/s) sunabilir.
4.  **Düşük KV Cache Belleği:** ExLlamaV2, 8-bit ve 4-bit KV Cache kuantalamasını yerleşik destekleyerek bağlam uzunluğu arttığında VRAM tüketimini minimize eder.

---

## 🆚 EXL2, GGUF ve AWQ Karşılaştırması

| Özellik | EXL2 | GGUF | AWQ / GPTQ |
| :--- | :--- | :--- | :--- |
| **Donanım Odağı** | Sadece NVIDIA GPU (CUDA) | CPU + GPU Hibrit, Apple Silicon | Sadece GPU |
| **Bit Seçenekleri** | Esnek / Küsuratlı (Örn: 4.5-bit) | Sabit (2, 3, 4, 5, 6, 8) | Sabit (Genellikle 4 veya 8) |
| **Çıkarım Hızı (GPU)** | **En Yüksek (Ekstrem)** | Orta | Yüksek |
| **Ölçeklenebilirlik** | Tek kullanıcı / Yerel çalışma | Tek kullanıcı / Hibrit | Çoklu kullanıcı / Üretim API |
| **Başlangıç Süresi** | Çok Hızlı (mmap) | Çok Hızlı (mmap) | Yavaş (GPU'ya yükleme süresi uzun) |

---

## 🚀 Adım Adım EXL2 Kuantalama Süreci

Bir modeli EXL2 formatına dönüştürmek için resmi `exllamav2` deposundaki betikler kullanılır. Bu süreç için bir kalibrasyon veri seti (genellikle Hugging Face'ten indirilen `.parquet` formatında ham metinler) gereklidir.

### 1. Kütüphane Kurulumu
```bash
pip install exllamav2
```

### 2. Modeli Ölçme (Measurement)
Kuantalama öncesi modelin katmanlarının hassasiyeti ve ağırlık profili çıkarılır. Bu işlem için kalibrasyon dataseti indirilir:
```bash
# Ölçüm komutunun çalıştırılması
python convert.py \
    -i /yol/huggingface/model-fp16 \
    -o /yol/gecici/olcum-klasoru \
    -c /yol/calibrations/wiki.parquet \
    -m /yol/gecici/measurement.json
```

### 3. Kuantalama Dosyasının Oluşturulması
Ölçüm verileri kullanılarak hedef bit değerinde (örn: 4.5 bit) nihai EXL2 modeli derlenir:
```bash
python convert.py \
    -i /yol/huggingface/model-fp16 \
    -o /yol/gecici/olcum-klasoru \
    -c /yol/calibrations/wiki.parquet \
    -m /yol/gecici/measurement.json \
    -b 4.5 \
    -cf /yol/hedef/exl2-model-4.5bit
```

---

## 🐍 ExLlamaV2 ile Python Üzerinden Çıkarım Örneği

Kuantalanmış EXL2 modelini Python ile çok hızlı bir şekilde koşturmak için aşağıdaki minimal şablon kullanılabilir:

```python
from exllamav2 import ExLlamaV2, ExLlamaV2Config, ExLlamaV2Cache, ExLlamaV2Tokenizer
from exllamav2.generator import ExLlamaV2BaseGenerator

# 1. Konfigürasyon ve Model Yükleme
config = ExLlamaV2Config()
config.model_dir = "/yol/hedef/exl2-model-4.5bit"
config.prepare()

model = ExLlamaV2(config)
model.load()

# 2. Tokenizer ve Cache Başlatma
tokenizer = ExLlamaV2Tokenizer(config)
cache = ExLlamaV2Cache(model, lazy = True) # KV Cache tahsisi

# 3. Jeneratör Oluşturma
generator = ExLlamaV2BaseGenerator(model, cache, tokenizer)

# 4. Yanıt Üretme
prompt = "Yapay zeka modellerinde EXL2 formatının önemi nedir?"
output = generator.generate_simple(prompt, max_new_tokens=128)
print(output)
```
