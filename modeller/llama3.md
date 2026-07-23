# 🦙 Llama 3 & 3.1 Model Ailesi

Meta tarafından geliştirilen Llama 3 ve güncellenmiş Llama 3.1 serisi, açık ağırlıklı (open-weights) modeller kategorisinde endüstri standartlarını belirleyen temel (foundation) dil modelleridir.

---

## 🏗️ Mimari Özellikler

*   **Geliştirici:** Meta AI
*   **Mimari:** Standart Dense (Yoğun) Auto-regressive Transformer.
*   **Parametre Boyutları:** 8B (8 Milyar), 70B (70 Milyar), 405B (405 Milyar).
*   **Token Sözlüğü (Vocabulary Size):** 128k (Llama 2'ye kıyasla daha zengin dil desteği ve daha verimli tokenizasyon).
*   **Dikkat (Attention) Mekanizması:** **GQA (Grouped-Query Attention)**. Bu mekanizma, key-value kafalarını gruplayarak çıkarım (inference) sırasındaki bellek bant genişliği ihtiyacını ve KV önbellek (Key-Value Cache) boyutunu ciddi oranda düşürür.
*   **Bağlam Penceresi (Context Window):** 
    *   Llama 3: 8,192 (8k) token
    *   Llama 3.1: 131,072 (128k) token (RoPE ölçeklendirme teknikleriyle genişletilmiştir).

---

## 💻 Donanım Gereksinimleri Matrisi

Aşağıdaki değerler modelin sadece bellekte kapladığı alanı ifade eder. Gerçek çıkarım sırasında bağlam (context) uzunluğuna göre VRAM ihtiyacı artacaktır.

| Model | Format / Kuantalama | Min. VRAM (Model) | Önerilen VRAM | Önerilen Donanım |
| :--- | :--- | :--- | :--- | :--- |
| **Llama 3.1 8B** | FP16 (Yarı Hassasiyet) | ~16 GB | 24 GB | RTX 3090 / 4090, A10G |
| **Llama 3.1 8B** | Q8_0 (8-bit GGUF) | ~8.5 GB | 12 GB | RTX 4070 (12GB), RTX 4080 |
| **Llama 3.1 8B** | Q4_K_M (4-bit GGUF) | ~4.8 GB | 8 GB | RTX 3060, Mac M2/M3 (16GB RAM) |
| **Llama 3.1 70B** | FP16 (Yarı Hassasiyet) | ~140 GB | 160 GB | 2x A100 (80GB) veya 4x RTX 3090/4090 |
| **Llama 3.1 70B** | IQ4_NL / Q4_K_M (4-bit) | ~40 GB | 48 GB | 2x RTX 3090/4090, A6000 |

---

## ⚙️ Çıkarım Optimizasyon Önerileri

1.  **KV Cache Kuantalaması:** Özellikle Llama 3.1 128k bağlam penceresi kullanıldığında, KV Cache bellek tüketimi modelin kendisinden fazla olabilir. vLLM veya llama.cpp üzerinde FP16 yerine **FP8 (8-bit Key-Value)** önbelleklemesi kullanmak, bağlam uzunluğu arttığında VRAM darboğazını engeller.
2.  **RoPE Alpha Değeri:** Llama 3.1 modellerinde bağlam penceresi yerleşik olarak 128k desteklenir. Ancak Llama 3 (8k) modellerini daha yüksek bağlamlarda çalıştırmak isterseniz, çıkarım motorunda RoPE frekans ölçekleme (yarn/linear) uygulanmalıdır.
