# 🧬 Microsoft Phi (Phi-3 & Phi-4) Model Ailesi

Microsoft tarafından geliştirilen **Phi** ailesi (özellikle Phi-3 ve Phi-4), geleneksel "daha büyük model daha iyidir" yaklaşımına meydan okuyan, yüksek kaliteli sentetik veriler ve özenle seçilmiş web içerikleriyle eğitilmiş **Küçük Dil Modeli (SLM - Small Language Model)** öncülerindendir. Phi modelleri, parametre boyutlarına kıyasla şaşırtıcı derecede yüksek mantık, kodlama ve matematik becerileri sergiler.

---

## 🏗️ Mimari Özellikler

*   **Geliştirici:** Microsoft GenAI Research
*   **Mimari Tipi:** Dense Auto-regressive Transformer.
*   **Parametre Seçenekleri:**
    *   **Phi-3 Mini:** 3.8B (3.8 Milyar)
    *   **Phi-3 Small:** 7B (7 Milyar)
    *   **Phi-3 Medium:** 14B (14 Milyar)
    *   **Phi-4:** 14B (14 Milyar - Gelişmiş akıl yürütme odaklı)
*   **Bağlam Penceresi (Context Window):** 
    *   **Phi-3 Mini/Medium:** 4k ve 128k (Short & Long Context) varyantları mevcuttur.
    *   **Phi-3 Small:** 8k ve 128k varyantları mevcuttur (Blok bazlı seyrek dikkat kullanır).
    *   **Phi-4:** 16k ve 128k seçenekleri.
*   **Dikkat (Attention) Mekanizması:**
    *   **Phi-3 Mini:** Multi-Head Attention (MHA).
    *   **Phi-3 Small:** Grouped-Query Attention (GQA) ve block-sparse attention.
    *   **Phi-3 Medium / Phi-4:** Grouped-Query Attention (GQA).
*   **Lisans:** **MIT Lisansı** (Hem ticari kullanım hem de modifikasyon için tamamen serbesttir).

---

## 💻 Donanım Gereksinimleri Matrisi

Aşağıdaki tablo, Phi modellerinin farklı boyutlarının yerel sistemlerde çalıştırılması için gerekli minimum ve önerilen donanım kaynaklarını özetler.

| Model | Hassasiyet / Kuantalama | Model Boyutu | Min. VRAM (Sadece Model) | Önerilen VRAM (Bağlam Dahil) | Hedef Donanım / Not |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Phi-3 Mini (3.8B)** | FP16 (Orijinal) | ~7.6 GB | ~8.0 GB | 10 GB | RTX 3060 (12GB), Mac M1/M2 (16GB) |
| **Phi-3 Mini (3.8B)** | Q4_K_M (4-bit GGUF) | ~2.2 GB | ~2.5 GB | 4 GB | Raspberry Pi 5 (8GB), Akıllı Telefonlar |
| **Phi-3 Small (7B)** | FP16 (Orijinal) | ~14.0 GB | ~15.0 GB | 18 GB | RTX 3090, RTX 4070 Ti, A10G |
| **Phi-3 Small (7B)** | Q4_K_M (4-bit GGUF) | ~4.2 GB | ~4.5 GB | 8 GB | RTX 3060 (12GB), Mac M-Serisi (8GB) |
| **Phi-4 (14B)** | FP16 (Orijinal) | ~28.0 GB | ~29.0 GB | 34 GB | 2x RTX 3090/4090, A100 40GB |
| **Phi-4 (14B)** | Q4_K_M (4-bit GGUF) | ~8.5 GB | ~9.0 GB | 12 GB | RTX 4070 (12GB), RTX 4060 Ti (16GB) |

---

## ⚡ Çıkarım (Inference) Motoru Uyumluluğu

*   **llama.cpp / Ollama:** Evet. GGUF formatındaki tüm Phi modelleri yerel CPU/GPU üzerinde sorunsuz çalışır. Ollama üzerinde `ollama run phi3` veya `ollama run phi4` komutuyla doğrudan çağrılabilir.
*   **vLLM:** Evet. Hugging Face üzerindeki resmi ağırlıklar (`microsoft/Phi-3-mini-128k-instruct`, `microsoft/phi-4`) ile doğrudan vLLM API sunucusu olarak ayağa kaldırılabilir.
*   **ExLlamaV2:** Evet. EXL2 formatındaki kuantalanmış modeller tek veya çoklu GPU üzerinde son derece hızlı (saniyede 100+ token) çalıştırılabilir.

---

## 🚀 Örnek Çalıştırma Kodu (Python - Hugging Face)

Aşağıdaki Python kodu, Hugging Face `transformers` kütüphanesini kullanarak `Phi-3-mini` modeliyle yerel olarak çıkarım yapmanızı sağlar:

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

# Model kimliğini belirle
model_id = "microsoft/Phi-3-mini-128k-instruct"

# Tokenizer ve modeli yükle
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(
    model_id, 
    device_map="auto", 
    torch_dtype="auto", 
    trust_remote_code=True
)

# Sohbet şablonunu oluştur
messages = [
    {"role": "user", "content": "Kuantum bilgisayarlar nasıl çalışır? Çok basit bir şekilde açıkla."}
]

# Giriş formatını şablona uyarla
prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)

# Boru hattı (pipeline) kurulumu ve çıkarım
generator = pipeline("text-generation", model=model, tokenizer=tokenizer)
outputs = generator(prompt, max_new_tokens=256, return_full_text=False)

print(outputs[0]["generated_text"])
```
