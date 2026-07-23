# 🚀 vLLM (Virtual Large Language Model) Orkestrasyon Rehberi

**vLLM**, özellikle üretim (production) ortamlarında, yüksek eşzamanlılık (high concurrency) ve yüksek verim (high throughput) gerektiren servisler için geliştirilmiş, Python tabanlı son derece optimize bir LLM çıkarım ve sunum motorudur.

---

## 🌟 vLLM'in Temel Teknolojileri

vLLM'i diğer çıkarım motorlarından (Hugging Face Transformers vb.) ayıran ve **24 kata kadar daha yüksek verim** sağlayan ana yenilikler şunlardır:

1.  **PagedAttention:** İşletim sistemlerindeki sanal bellek (virtual memory) yönetimindeki sayfalama (paging) mantığını, LLM çıkarımında kullanılan **Key-Value (KV) Cache** yapısına uyarlar. KV önbellekleri bellekte ardışık olarak tutulmak yerine dinamik olarak "sayfalar" halinde dağıtılır. Bu sayede bellek fragmantasyonu sıfıra iner ve VRAM'in neredeyse %100'ü verimli kullanılır.
2.  **Sürekli Gruplama (Continuous Batching):** Gelen istekleri sabit batchler halinde gruplayıp bekletmek yerine, her token üretim döngüsünde yeni istekleri batch içerisine dinamik olarak ekler veya biten istekleri çıkartır.
3.  **Kuantalama Desteği:** AWQ, GPTQ, FP8 ve INT8/INT4 formatlarını donanım hızlandırmalı çekirdeklerle destekler.

---

## 💻 Kurulum Gereksinimleri

vLLM, GPU mimarilerine sıkı sıkıya bağlıdır. Öncelikle CUDA ve uygun PyTorch sürümlerinin kurulu olması gerekir.

```bash
pip install vllm
```
*Not: vLLM şu anda Linux işletim sistemlerinde kararlı çalışmaktadır. Windows üzerinde WSL2 (Windows Subsystem for Linux) kullanılarak çalıştırılması önerilir.*

---

## 🚀 API Sunucusu Olarak Başlatma (OpenAI Uyumlu)

vLLM, yerleşik bir FastAPI sunucusu barındırır. Bu sunucu OpenAI API standartlarıyla tamamen uyumludur.

```bash
python -m vllm.entrypoints.openai.api_server \
    --model meta-llama/Meta-Llama-3-8B-Instruct \
    --port 8000 \
    --gpu-memory-utilization 0.90 \
    --max-model-len 4096
```

### Önemli Başlatma Parametreleri

*   `--model`: Hugging Face model kimliği veya yerel dizin yolu.
*   `--gpu-memory-utilization`: Model ve KV Cache için ayrılacak GPU bellek oranı (0.90 = %90 VRAM ayrılır). Kalan bellek diğer sistem süreçleri için bırakılır.
*   `--max-model-len`: Modelin işleyebileceği maksimum bağlam penceresi. VRAM yetersiz kaldığında bu değer düşürülerek KV cache boyutu küçültülebilir.
*   `--tensor-parallel-size`: Çoklu GPU sistemlerinde modeli bölerek paralel çalıştırmak için GPU sayısı girilir (Örn: `--tensor-parallel-size 2` model yükünü 2 ekran kartına dağıtır).
*   `--pipeline-parallel-size`: Katman düzeyinde paralellik (Pipeline parallelism) için GPU sayısı.
*   `--quantization`: Kuantalanmış modeller için kuantalama türü (`awq`, `gptq`, `fp8` vb.).

---

## ⚡ vLLM Performans İpuçları

1.  **VRAM Darboğazı ve `Out of Memory` Hataları:** Eğer vLLM başlatılırken hata alıyorsanız, `--gpu-memory-utilization` parametresini `0.80` veya `0.85` değerine çekmeyi deneyin ya da `--max-model-len` değerini küçültün.
2.  **Multimodal Desteği:** vLLM, görsel girdi kabul eden (Vision-Language Models) Llama 3.2 Vision gibi modelleri yerel olarak destekler. `--limit-mm-per-prompt` parametresiyle çoklu görsel işleme limitleri ayarlanabilir.
3.  **Hızlandırma (LoRA Desteği):** Temel bir modeli çalıştırırken, üzerine dinamik olarak ince ayarlanmış LoRA adaptörleri ekleyebilirsiniz:
    ```bash
    --enable-lora --lora-modules adapter1=/yol/to/lora
    ```
