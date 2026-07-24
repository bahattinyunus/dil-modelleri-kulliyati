# 🐪 Cohere Command R & Command R+ Model Ailesi

Cohere tarafından geliştirilen **Command R** ve **Command R+**, kurumsal düzeyde **Retrieval-Augmented Generation (RAG)** (Arama Destekli Üretim) ve **Tool/Function Calling** (Araç Kullanımı) görevleri için özel olarak optimize edilmiş, yüksek performanslı ve çok dilli (multilingual) model ailesidir.

---

## 🏗️ Mimari Özellikler

*   **Geliştirici:** Cohere
*   **Mimari Tipi:** Dense Auto-regressive Transformer.
*   **Parametre Seçenekleri:**
    *   **Command R:** ~35B (35 Milyar)
    *   **Command R+:** ~104B (104 Milyar)
*   **Öne Çıkan Odak Alanı:**
    *   **RAG Optimizasyonu:** Model, dış veri kaynaklarından gelen gürültülü veya uzun dokümanları analiz edip doğrulanabilir yanıtlar üretmek (citation/kaynakça göstermek) üzere özel olarak eğitilmiştir.
    *   **Çoklu Araç Çağırma (Multi-Step Tool Use):** Karmaşık görevleri çözmek için ardışık olarak birden fazla API'yi çağırıp sonuçları birleştirebilir.
    *   **10 Farklı Dilde Üst Düzey Destek:** Türkçe dahil olmak üzere 10 ana dilde yüksek kaliteli performans sağlar.
*   **Bağlam Penceresi (Context Window):** 128,000 (128k) token.
*   **Dikkat (Attention) Mekanizması:** Grouped-Query Attention (GQA).
*   **Lisans:** **CC-BY-NC-4.0** (Ticari olmayan araştırmalar için ücretsizdir. Ticari kullanım için Cohere lisansı gerektirir).

---

## 💻 Donanım Gereksinimleri Matrisi

Aşağıdaki tablo, Command R ailesinin yerel sistemlerde çalıştırılması için gerekli VRAM miktarlarını özetler.

| Model | Hassasiyet / Kuantalama | Model Boyutu | Min. VRAM (Sadece Model) | Önerilen VRAM (Bağlam Dahil) | Hedef Donanım / Not |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Command R (35B)** | FP16 (Orijinal) | ~70 GB | ~72 GB | 80 GB+ | Sunucu Sınıfı (A100 80GB / H100) |
| **Command R (35B)** | Q4_K_M (4-bit GGUF) | ~20 GB | ~21 GB | 24 GB | Tek RTX 3090 / 4090 (24GB VRAM) |
| **Command R (35B)** | Q8_0 (8-bit GGUF) | ~37 GB | ~38 GB | 44 GB+ | 2x RTX 3090/4090, Mac Studio 64GB |
| **Command R+ (104B)**| FP16 (Orijinal) | ~208 GB | ~215 GB | 240 GB+ | 3x A100 80GB, 8x RTX 3090/4090 |
| **Command R+ (104B)**| Q4_K_M (4-bit GGUF) | ~59 GB | ~60 GB | 68 GB | 3x RTX 3090/4090, Mac Studio 96GB+ |
| **Command R+ (104B)**| Q8_0 (8-bit GGUF) | ~109 GB | ~111 GB | 128 GB+ | 6x RTX 3090/4090, Mac Studio 128GB+ |

---

## ⚡ Çıkarım (Inference) Motoru Uyumluluğu

*   **llama.cpp / Ollama:** Evet. `ollama run command-r` ve `ollama run command-r-plus` şeklinde kolayca çalıştırılabilir.
*   **vLLM:** Evet. `CohereForCausalLM` sınıfı vLLM tarafından yerel olarak desteklenir. Özellikle yüksek bağlam gerektiren çoklu RAG sorgularında vLLM'in PagedAttention mimarisiyle yüksek verim sunar.
*   **ExLlamaV2:** Evet. EXL2 formatındaki kuantalamalar özellikle tek/çift RTX 4090 kullanan sistemlerde yüksek hızlı çıkarım için tercih edilir.

---

## 🚀 Örnek Çalıştırma Kodu (Python - Hugging Face)

Command R modelini Hugging Face Transformers ile yerel olarak yükleyip çalıştırmak için:

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

model_id = "CohereForAI/c4ai-command-r-v01"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(
    model_id, 
    torch_dtype=torch.bfloat16, 
    device_map="auto"
)

# Sohbet biçimlendirmesi
messages = [
    {"role": "user", "content": "Türkiye'nin başkenti neresidir ve en önemli tarihi yerlerinden 3 tanesini sırala."}
]
input_ids = tokenizer.apply_chat_template(
    messages, 
    tokenize=True, 
    add_generation_prompt=True, 
    return_tensors="pt"
).to(model.device)

# Üretim ayarları
gen_tokens = model.generate(
    input_ids, 
    max_new_tokens=256, 
    temperature=0.3,
    do_sample=True
)

# Yanıtı çözümleme
gen_text = tokenizer.decode(gen_tokens[0][input_ids.shape[-1]:], skip_special_tokens=True)
print(gen_text)
```
