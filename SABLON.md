# 📝 [Model Ailesi / Model Adı]

[Modelin kısa bir tanımı, hangi amaçla geliştirildiği ve arkasındaki geliştirici/organizasyon bilgisi buraya yazılır.]

---

## 🏗️ Mimari Özellikler

*   **Geliştirici:** [Örn: Meta, Google, Mistral AI]
*   **Mimari Tipi:** [Örn: Dense Transformer, Sparse MoE]
*   **Parametre Seçenekleri:** [Örn: 8B, 70B, 400B]
*   **Bağlam Penceresi (Context Window):** [Örn: 128k token]
*   **Dikkat (Attention) Mekanizması:** [Örn: GQA (Grouped-Query Attention), MQA, MHA]
*   **Lisans:** [Örn: Llama 3 License, Apache-2.0, MIT]

---

## 💻 Donanım Gereksinimleri Matrisi

Aşağıdaki tablo, modelin farklı kuantalama (quantization) seviyelerinde ihtiyaç duyduğu minimum ve önerilen **VRAM** miktarlarını gösterir.

| Parametre Boyutu | Hassasiyet (Precision) | Min. VRAM (Sadece Model) | Önerilen VRAM (Bağlam Dahil) | Hedef Donanım Kartı |
| :--- | :--- | :--- | :--- | :--- |
| **8B** | FP16 (16-bit) | ~16 GB | ~24 GB | RTX 3090 / 4090, A10G |
| **8B** | INT8 (8-bit) | ~8.5 GB | ~12 GB | RTX 3080, RTX 4070 (12GB) |
| **8B** | INT4 (4-bit / GGUF) | ~4.8 GB | ~8 GB | RTX 3060 (12GB), Mac M2/M3 (8GB+) |
| **70B** | INT4 (4-bit) | ~39 GB | ~48 GB | 2x RTX 3090/4090, A100 40GB |

> [!NOTE]
> VRAM hesaplamalarında, modelin ham ağırlıklarının kapladığı alanın üzerine, bağlam uzunluğuna bağlı olarak artan **KV Cache (Key-Value Belleği)** gereksinimi de eklenmelidir.

---

## ⚡ Çıkarım (Inference) Motoru Uyumluluğu

*   **llama.cpp / Ollama:** [Evet/Hayır - GGUF dosyaları mevcut mu?]
*   **vLLM:** [Evet/Hayır - HuggingFace reposundan direkt yüklenebiliyor mu?]
*   **ExLlamaV2:** [Evet/Hayır - EXL2 kuantalama desteği var mı?]

---

## 🚀 Örnek Çalıştırma Kodu (Python / CLI)

Modelin yerel olarak nasıl çalıştırılacağına dair kısa bir kod bloğu ekleyin.

```python
# Örnek Hugging Face Transformers kullanımı
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

model_id = "kullanici/model-adi"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(
    model_id, 
    torch_dtype=torch.bfloat16, 
    device_map="auto"
)

# ... devamı
```
