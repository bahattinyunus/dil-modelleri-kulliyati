# 💎 Gemma 2 Model Ailesi

Google tarafından geliştirilen Gemma 2 (2B, 9B ve 27B), hafif ve taşınabilir olmasına rağmen kendi parametre sınıfındaki daha büyük modelleri geride bırakan, Google DeepMind imzalı açık ağırlıklı dil modelidir.

---

## 🏗️ Mimari Özellikler

*   **Geliştirici:** Google DeepMind
*   **Mimari:** Dense Auto-regressive Transformer.
*   **Parametre Seçenekleri:** 2B (2.6B), 9B (9.2B), 27B (27.2B).
*   **Logit Soft-Capping:** 
    *   Çıkarım sırasında logit değerlerinin (olasılık dağılımlarının) aşırı uçlara kaçmasını engellemek için yumuşak sınırlama (soft-capping) uygulanır.
    *   Bu yöntem, modelin daha stabil çalışmasını sağlar ancak bazı çıkarım motorlarının (eski sürümler) bu mimariyle uyumlu olmasını zorlaştırır.
*   **Dikkat (Attention) Mekanizması:**
    *   **Grouped-Query Attention (GQA):** 9B ve 27B modellerinde KV cache bellek tüketimini azaltmak için kullanılır.
    *   **Interleaved/Sliding Window Attention:** Yerel bağlam ve global bağlamı birleştiren kayan pencere dikkat mekanizması sayesinde verimli bağlam taraması yapılır.
*   **Bağlam Penceresi (Context Window):** 8,192 (8k) token.

---

## 💻 Donanım Gereksinimleri Matrisi

Aşağıdaki tablo Gemma 2 modellerinin çalıştırılması için gerekli bellek gereksinimlerini özetler.

| Model | Format / Kuantalama | Min. VRAM (Model) | Önerilen VRAM | Hedef Donanım |
| :--- | :--- | :--- | :--- | :--- |
| **Gemma 2 2.6B** | FP16 (16-bit) | ~5.5 GB | 8 GB | RTX 3060, RTX 4060, Jetson Orin |
| **Gemma 2 2.6B** | Q4_K_M (4-bit GGUF) | ~1.8 GB | 4 GB | Raspberry Pi 5 (8GB), Giriş Seviyesi Telefonlar |
| **Gemma 2 9B** | FP16 (16-bit) | ~19 GB | 24 GB | RTX 3090 / 4090, RTX 5000 |
| **Gemma 2 9B** | Q8_0 (8-bit GGUF) | ~9.8 GB | 12 GB | RTX 4070 (12GB), RTX 4060 Ti (16GB) |
| **Gemma 2 9B** | Q4_K_M (4-bit GGUF) | ~5.5 GB | 8 GB | RTX 3070 (8GB), Mac M-Serisi |
| **Gemma 2 27B** | FP16 (16-bit) | ~55 GB | 64 GB | 2x RTX 3090/4090, A100 40GB |
| **Gemma 2 27B** | Q4_K_M (4-bit GGUF) | ~16.5 GB | 24 GB | Tek RTX 3090 / 4090, Mac Studio |

---

## 🛠️ Gemma 2 Çalıştırırken Dikkat Edilmesi Gerekenler

1.  **Güncel Kütüphane Sürümü:** Gemma 2, "Logit Soft-Capping" kullandığından ötürü `transformers` kütüphanesinin en az `v4.42.0` sürümünü, `llama.cpp`'nin ise Temmuz 2024 sonrası bir sürümünü gerektirir. Eski sürümlerde model anlamsız çıktılar üretir (NaN veya sonsuz döngü).
2.  **Öğretmen-Öğrenci Yaklaşımı (Knowledge Distillation):** Gemma 2 2B ve 9B modelleri, daha büyük modellerin (Gemma 27B ve üzeri) çıktılarından damıtılarak eğitilmiştir. Bu sayede kendi sınıflarındaki ham modellerden çok daha yüksek mantıksal akıl yürütme kabiliyetine sahiptirler.
3.  **Sistem Entegrasyonu:** Gemma 2 2.6B, uç noktalarda (Edge AI), akıllı telefonlarda ve robotik kontrol birimlerinde yerel asistan olarak çalışmak üzere optimize edilmiş en başarılı küçük modellerden biridir.
