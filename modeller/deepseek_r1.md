# 🧠 DeepSeek-R1 Akıl Yürütme (Reasoning) Modeli

DeepSeek tarafından geliştirilen DeepSeek-R1, büyük dil modellerinde "akıl yürütme" (reasoning) ve "düşünme zinciri" (chain-of-thought) süreçlerini yeni bir boyuta taşıyan, açık kaynak dünyasında çığır açmış bir model ailesidir.

---

## 🏗️ Mimari Özellikler

*   **Geliştirici:** DeepSeek
*   **Mimari:** 
    *   **DeepSeek-R1 (Orijinal):** **Multi-head Latent Attention (MLA)** ve **DeepSeekMoE** (Seyrek Uzmanlar Karışımı) mimarilerini kullanan DeepSeek-V3 tabanlı akıl yürütme modeli.
    *   **Distilled Sürümler:** Qwen (1.5B, 7B, 14B, 32B) ve Llama (8B, 70B) mimarilerine R1'in akıl yürütme çıktılarından (distillation) ince ayar yapılmış dense varyantlar.
*   **Parametre Boyutları:**
    *   **DeepSeek-R1:** Toplam ~671 Milyar parametre (Çıkarım sırasında token başına **37 Milyar aktif** parametre).
    *   **Damıtılmış (Distilled) Seriler:** 1.5B, 7B, 8B, 14B, 32B, 70B.
*   **Dikkat (Attention) Mekanizması:** Orijinal R1 modelinde **MLA (Multi-head Latent Attention)** kullanılır. Bu mekanizma, key-value vektörlerini düşük boyutlu bir alana sıkıştırarak çıkarım sırasında KV Cache boyutunu standart GQA'e göre **%90'a varan oranda** azaltır.
*   **Bağlam Penceresi (Context Window):** 128,000 (128k) token.
*   **Lisans:** **MIT Lisansı** (Hem ticari kullanım hem de modifikasyon için tamamen serbesttir).

---

## 💻 Donanım Gereksinimleri Matrisi

Farklı DeepSeek-R1 varyantlarının yerel (local) sistemlerde çalıştırılması için gerekli bellek gereksinimleri:

| Model Varyantı | Format / Kuantalama | Toplam Boyut | Min. VRAM (Sadece Model) | Önerilen VRAM (Bağlam Dahil) | Hedef Donanım / Not |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **R1 (Orijinal 671B)** | BF16 (Orijinal) | ~1.3 TB | ~1340 GB | 1450 GB+ | Sunucu sınıfı (8x H100 80GB) |
| **R1 (Orijinal 671B)** | Q4_K_M (4-bit GGUF) | ~380 GB | ~385 GB | 420 GB+ | 16x RTX 3090/4090 cluster / CPU RAM |
| **R1-Distill-Llama-70B**| Q4_K_M (4-bit GGUF) | ~43 GB | ~43 GB | 48 GB | 2x RTX 3090/4090, Mac Studio 64GB |
| **R1-Distill-Qwen-32B** | Q4_K_M (4-bit GGUF) | ~20 GB | ~20 GB | 24 GB | Tek RTX 3090 / 4090 (24GB VRAM) |
| **R1-Distill-Qwen-14B** | Q4_K_M (4-bit GGUF) | ~9.0 GB | ~9.5 GB | 12 GB | RTX 4070 (12GB), RTX 4060 Ti (16GB) |
| **R1-Distill-Llama-8B**  | Q4_K_M (4-bit GGUF) | ~4.8 GB | ~4.9 GB | 8 GB | RTX 3060 (12GB), Mac M1/M2 (16GB RAM) |
| **R1-Distill-Qwen-1.5B**| Q4_K_M (4-bit GGUF) | ~1.1 GB | ~1.2 GB | 3 GB | Raspberry Pi 5, Akıllı Telefonlar |

---

## 🧠 Akıl Yürütme (Thinking Process) ve Çıkarım Mantığı

DeepSeek-R1, diğer modellerden farklı olarak soruyu doğrudan yanıtlamak yerine, arka planda bir "düşünme süreci" yürütür.

1.  **Düşünme Etiketleri (`<think>`):** Model çıkarım yaparken ilk olarak `<think>` etiketini açar. Bu etiket altında hatasını düzeltme, alternatif yollar arama ve mantıksal doğrulama adımlarını (düşünce zincirini) gerçekleştirir. Düşünme tamamlandığında `</think>` etiketini kapatarak nihai yanıtı vermeye başlar.
2.  **API Seviyesinde Düşünme Sürecini Gizleme/Gösterme:**
    *   API sunucuları (Ollama, vLLM vb.) varsayılan olarak bu akıl yürütme tokenlarını da akışlı (stream) olarak istemciye gönderir.
    *   Kullanıcı arayüzlerinde (UI) bu düşünme sürecini katlanabilir (collapsible) bir blok olarak göstermek veya terminalde farklı renkle yazdırmak iyi bir kullanıcı deneyimi sağlar.
3.  **Sıcaklık (Temperature) Ayarı:** DeepSeek, R1 modellerinin akıl yürütme yeteneğini bozmamak için çıkarım sırasında temperature değerinin **0.6** civarında tutulmasını önermektedir. Çok yüksek sıcaklık değerleri modelin düşünme zincirini bozarak mantıksız döngülere girmesine neden olabilir.
