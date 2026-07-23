# ⚡ AWQ vs GPTQ Kuantalama Rehberi (GPU Odaklı Optimizasyon)

Sunucu ortamlarında ve tamamen GPU üzerinde çalışan çıkarım (inference) senaryolarında, GGUF gibi CPU/GPU hibrit formatlar yerine doğrudan GPU çekirdeklerine (Tensor Cores) göre optimize edilmiş **AWQ (Activation-aware Weight Quantization)** ve **GPTQ (Generalized Post-Training Quantization)** formatları tercih edilir.

---

## 🆚 AWQ ve GPTQ Karşılaştırma Matrisi

| Özellik | AWQ (Activation-aware Weight Quantization) | GPTQ (Generalized Post-Training Quantization) |
| :--- | :--- | :--- |
| **Kuantalama Metodu** | Önemli ağırlıkları (aktivasyon gözlemlerine dayanarak) korur, diğerlerini kuantalar. | İkinci türev Taylor açılımları kullanarak ağırlık hatalarını minimize eder. |
| **Doğruluk (Kalite)** | **Daha Yüksek**. Özellikle 4-bit seviyesinde bilgi kaybı minimumdur. | İyi, fakat çok küçük (örn: 3B, 7B) modellerde 4-bit seviyesinde sapmalar yaşanabilir. |
| **Hız (Çıkarım Verimi)** | Genellikle vLLM ve TensorRT ile en hızlı çıkarım verimini sunar. | Yüksek hız, ancak vLLM optimizasyonlarında AWQ son dönemde daha kararlıdır. |
| **Dönüştürme Süresi** | **Hızlı**. Bir kalibrasyon veri setiyle kısa sürede kuantalanır. | **Yavaş**. Büyük modeller için yoğun matris hesaplamaları gerektirir. |
| **Öncelikli Kullanım** | vLLM, TensorRT-LLM, AutoAWQ | AutoGPTQ, ExLlamaV2 (ExLlama formatı GPTQ tabanlıdır) |

---

## 🛠️ AWQ (Activation-aware Weight Quantization) Nedir?

Geleneksel kuantalama yöntemleri tüm ağırlıklara eşit davranır. Ancak araştırmalar, bir modeldeki ağırlıkların sadece **%1'inin** modelin performansı için kritik olduğunu göstermiştir.

AWQ, modelden örnek veriler geçirerek hangi aktivasyon kanallarının en aktif olduğunu (yani en önemli ağırlıkları) belirler. Bu kritik %1'lik ağırlıkları FP16/BF16 olarak korurken, kalan %99'luk ağırlıkları 4-bite sıkıştırır. Böylece model boyutu küçülürken zeka kaybı neredeyse sıfıra iner.

---

## 🚀 vLLM Üzerinde AWQ/GPTQ Çalıştırma

vLLM, AWQ ve GPTQ modellerini yerleşik (native) olarak destekler. Dosyaları doğrudan Hugging Face üzerinden çekebilir.

### vLLM ile AWQ Model Sunumu (API Server)
Bir AWQ modelini OpenAI uyumlu API sunucusu olarak ayağa kaldırmak için:

```bash
python -m vllm.entrypoints.openai.api_server \
    --model TheBloke/Llama-3-8B-Instruct-AWQ \
    --quantization awq \
    --port 8000 \
    --gpu-memory-utilization 0.90 \
    --max-model-len 8192
```

### vLLM ile GPTQ Model Sunumu (API Server)
```bash
python -m vllm.entrypoints.openai.api_server \
    --model TheBloke/Llama-3-8B-Instruct-GPTQ \
    --quantization gptq \
    --port 8000
```

---

## 💡 Hangi Formatı Seçmelisiniz?

*   **vLLM veya Hugging Face TGI** kullanarak bir API sunucusu kuruyorsanız: **AWQ** tercih edin. Kalite koruması daha iyidir ve vLLM ile mükemmel ölçeklenir.
*   **Tek bir tüketici GPU'su (Örn: RTX 3090/4090)** üzerinde yerel olarak en yüksek token/saniye hızına ulaşmak istiyorsanız: GPTQ tabanlı **EXL2** formatını ve **ExLlamaV2** çıkarım motorunu tercih edin.
