# 💚 NVIDIA TensorRT-LLM Orkestrasyon Rehberi

**TensorRT-LLM**, NVIDIA GPU'larda (Ampere, Ada Lovelace, Hopper ve Blackwell mimarileri) büyük dil modellerinin (LLM) çıkarım (inference) performansını en üst düzeye çıkarmak için geliştirilmiş, açık kaynaklı bir kütüphanedir. 

NVIDIA'nın derin öğrenme derleyicisi **TensorRT** üzerine inşa edilen bu sistem; bellek tüketimini azaltan, gecikmeyi (latency) düşüren ve saniyede işlenen token sayısını (throughput) maksimize eden son teknoloji optimizasyonları bir araya getirir.

---

## 🌟 TensorRT-LLM Optimizasyon Teknolojileri

TensorRT-LLM'in en yüksek GPU çıkarım performansını vermesini sağlayan temel teknikler:

1.  **In-Flight Batching (Dinamik Gruplama):** Klasik batching yöntemlerinde, gruptaki tüm istekler tamamlanana kadar yeni istek alınamaz. In-Flight Batching ise her bir çıkarım döngüsünde (iteration-level) tamamlanan istekleri gruptan çıkartıp yeni gelen istekleri gruba ekler. Bu sayede GPU boşta kalmaz ve verim katlanır.
2.  **Gelişmiş Paralellik (TP & PP):**
    *   **Tensor Parallelism (TP):** Tek bir katmandaki matris çarpımlarını birden fazla GPU'ya böler. Çok düşük gecikme gerektiren durumlar için idealdir.
    *   **Pipeline Parallelism (PP):** Modelin katmanlarını GPU'lar arasında ardışık olarak böler (Örn: 1-40. katmanlar GPU 0'da, 41-80. katmanlar GPU 1'de). Bellek sınırlarını aşmak için kullanılır.
3.  **PagedAttention:** vLLM'e benzer şekilde, Key-Value (KV) önbellek belleğini dinamik olarak yöneterek bellek israfını önler.
4.  **Hassas Kuantalama Desteği:** FP8 (Hopper ve sonrası), INT8, INT4 (AWQ/GPTQ) ve SmoothQuant destekleri sayesinde doğruluk kaybı minimumda tutularak hız ve bellek kazanımı sağlanır.

---

## 🔄 Çalışma Akışı (Workflow)

TensorRT-LLM kullanımı diğer motorlara göre daha yüksek kurulum ve derleme (compilation) adımları gerektirir. Süreç temel olarak 4 aşamadan oluşur:

```mermaid
graph TD
    A[Hugging Face Ağırlıkları] --> B[Ağırlık Dönüştürme / Kuantalama]
    B --> C[Modeli Derleme trt-llm-build]
    C --> D[TensorRT Motoru .engine]
    D --> E[Triton Inference Server ile Dağıtım]
```

### 1. Model Ağırlıklarını Dönüştürme
Ham Hugging Face modelleri ilk aşamada TensorRT-LLM'in anlayacağı ara formata dönüştürülür:
```bash
python convert_checkpoint.py \
    --model_dir /yol/meta-llama-3-8b \
    --output_dir /yol/llama-checkpoint \
    --dtype bfloat16
```

### 2. Model Motorunu Derleme (`trt-llm-build`)
Dönüştürülen ağırlıklar, hedef GPU mimarisine özel olarak optimize edilip tek bir `.engine` dosyası halinde derlenir:
```bash
trt-llm-build \
    --checkpoint_dir /yol/llama-checkpoint \
    --output_dir /yol/llama-engine \
    --gemm_plugin float16 \
    --max_batch_size 8 \
    --max_input_len 4096 \
    --max_output_len 2048
```
*Not: Bu derleme adımı GPU'ya özeldir. Örneğin RTX 4090 üzerinde derlenen bir `.engine` dosyası A100 üzerinde çalıştırılamaz.*

### 3. Çıkarım Çalıştırma
Derlenen motor Python API'si ile doğrudan çalıştırılabilir:
```python
from tensorrt_llm import ModelRunner

runner = ModelRunner.from_dir(engine_dir="/yol/llama-engine")
outputs = runner.generate(
    batch_input_ids=[[101, 2054, 2003, 1037, 102]], 
    max_new_tokens=100
)
```

---

## 🏢 Triton Inference Server ile Canlıya Alma (Production)

Büyük ölçekli üretim sistemlerinde TensorRT-LLM genellikle **Triton Inference Server** ile birlikte kullanılır. Triton, istemcilerden gelen gRPC/HTTP isteklerini alır, kuyruğa sokar ve TensorRT-LLM motoruna In-Flight Batching protokolüyle ileterek servis sağlar.

### Karşılaştırma Matrisi

| Özellik | Ollama | vLLM | TensorRT-LLM + Triton |
| :--- | :--- | :--- | :--- |
| **Kurulum Zorluğu** | Çok Kolay | Orta | Çok Zor (Derleme Gerekli) |
| **Hedef Donanım** | CPU/GPU (Genel) | NVIDIA GPU / AMD | Sadece NVIDIA GPU |
| **Max. Performans** | Orta | Yüksek | **En Yüksek (Kurumsal Lider)** |
| **Kullanım Amacı** | Yerel Geliştirme | Hızlı API Sunucusu | Büyük Ölçekli Üretim Sunucuları |
