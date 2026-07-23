# 🐉 Qwen 2.5 Model Ailesi

Alibaba Cloud bünyesindeki Qwen ekibi tarafından geliştirilen Qwen 2.5 serisi, hem genel yeteneklerde hem de kodlama (Qwen2.5-Coder) ve matematik (Qwen2.5-Math) gibi dikey alanlarda dünya genelinde en başarılı açık ağırlıklı (open-weights) dil modelleri arasında yer alır.

---

## 🏗️ Mimari Özellikler

*   **Geliştirici:** Alibaba Cloud (Qwen Team)
*   **Mimari:** Standart Dense Auto-regressive Transformer.
*   **Parametre Boyutları:** 0.5B, 1.5B, 3B, 7B, 14B, 32B, 72B (Ayrıca 1B ve 3B Coder modelleri ve 2.5-MoE versiyonu da mevcuttur).
*   **Token Sözlüğü (Vocabulary Size):** ~151k token. Bu zengin kelime dağarcığı, özellikle Türkçe dahil olmak üzere Latin dışı alfabeler ve çok dilli (multilingual) görevlerde mükemmel verimlilik sağlar.
*   **Dikkat (Attention) Mekanizması:** **Grouped-Query Attention (GQA)** (3B ve daha büyük modellerde aktiftir; çıkarım sırasında KV Cache boyutunu optimize eder).
*   **Bağlam Penceresi (Context Window):** Yerel olarak **128,000 (128k) token** desteği. (Maksimum yanıt üretimi/generation limiti varsayılan olarak 8k tokendir).
*   **Lisans:** 0.5B - 32B modelleri **Apache-2.0** lisanslıdır. 72B modeli ise ticari kullanıma izin veren **Qwen License** tabanlıdır.

---

## 💻 Donanım Gereksinimleri Matrisi

Qwen 2.5 modellerinin farklı kuantalama seviyelerinde ihtiyaç duyduğu yaklaşık bellek tüketimi:

| Model Parametresi | Format / Kuantalama | Min. VRAM (Model) | Önerilen VRAM | Hedef Donanım |
| :--- | :--- | :--- | :--- | :--- |
| **Qwen 2.5 1.5B** | FP16 (Yarı Hassasiyet) | ~3.2 GB | ~5 GB | Jetson Nano, Giriş Seviyesi GPU'lar |
| **Qwen 2.5 1.5B** | Q4_K_M (4-bit GGUF) | ~1.1 GB | ~3 GB | Raspberry Pi 4/5, Akıllı Telefonlar |
| **Qwen 2.5 7B** | FP16 (Yarı Hassasiyet) | ~15 GB | ~20 GB | RTX 3090 / 4090, RTX 4070 Ti Super (16GB) |
| **Qwen 2.5 7B** | Q8_0 (8-bit GGUF) | ~8.0 GB | ~11 GB | RTX 4060 Ti (16GB), RTX 4070 (12GB) |
| **Qwen 2.5 7B** | Q4_K_M (4-bit GGUF) | ~4.7 GB | ~8 GB | RTX 3060 (12GB), Mac M1/M2/M3 (16GB RAM) |
| **Qwen 2.5 14B** | FP16 (Yarı Hassasiyet) | ~30 GB | ~38 GB | 2x RTX 3090/4090, A100 |
| **Qwen 2.5 14B** | Q4_K_M (4-bit GGUF) | ~9.2 GB | ~14 GB | RTX 4070 Ti Super, RTX 3090/4090 |
| **Qwen 2.5 32B** | Q4_K_M (4-bit GGUF) | ~20 GB | ~26 GB | Tek RTX 3090 / 4090 (24GB VRAM) |
| **Qwen 2.5 72B** | Q8_0 (8-bit GGUF) | ~77 GB | ~90 GB | 4x RTX 3090/4090, Mac Studio 128GB |
| **Qwen 2.5 72B** | Q4_K_M (4-bit GGUF) | ~43 GB | ~52 GB | 2x RTX 3090/4090 (24GB), Mac Studio 64GB |

---

## 🛠️ Çıkarım ve Entegrasyon Notları

1.  **Dikey Modeller (Coder & Math):**
    *   **Qwen2.5-Coder:** Kod üretimi ve hata ayıklama konusunda 32B ve 72B sürümleri GPT-4o seviyesinde başarım gösterir. Yerel geliştirme ajanları (Cursor, VS Code vb.) için mükemmel bir alternatiftir.
    *   **Qwen2.5-Math:** Matematiksel akıl yürütme yetenekleri gelişmiş, Chain-of-Thought (Düşünce Zinciri) yöntemlerine optimize edilmiş varyanttır.
2.  **Yüksek Hızlı Tokenizer:** 151k boyutundaki tokenizer, İngilizce dışındaki dillerde (özellikle Türkçe) token birleştirme oranını (compression ratio) artırır. Bu durum, modelin Türkçe metin üretirken daha az token harcamasını ve dolayısıyla daha hızlı (saniyede daha fazla kelime) yazmasını sağlar.
3.  **YaRN/RoPE Yapılandırması:** 128k bağlam penceresini tam kapasite kullanırken çıkarım motorlarında (vLLM veya llama.cpp) `rope_scaling` parametrelerinin doğru ayarlandığından emin olunmalıdır.
