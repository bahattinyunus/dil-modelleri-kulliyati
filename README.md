# 📚 Dil Modelleri Külliyatı

![Dil Modelleri Külliyatı Banner](assets/banner.jpg)

[![Lisans: MIT](https://img.shields.io/badge/Lisans-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Mimari: C++ & Python](https://img.shields.io/badge/Ekosistem-C%2B%2B_%7C_Python-blue.svg)]()
[![Güncellenme: 2026](https://img.shields.io/badge/Durum-G%C3%BCncel-success.svg)]()

**Dil Modelleri Külliyatı**, ekosistemdeki Büyük Dil Modellerinin (LLM) donanım gereksinimlerini, mimari farklılıklarını (Dense vs. MoE), sistem entegrasyonlarını ve optimizasyon süreçlerini sistematik bir şekilde haritalandıran kapsamlı bir açık kaynak arşividir.

Bu deponun amacı "hangi model daha zeki" tartışmasından ziyade; **"hangi model, hangi donanımda, hangi mimariyle en optimize şekilde çalışır?"** sorusuna mühendislik odaklı bir yanıt vermektir.

---

## 📑 İçindekiler
1. [Açık Kaynaklı (Ağırlıkları Açık) Modeller](#-açık-kaynaklı-modeller)
2. [Kapalı Kaynak (Ticari API) Modeller](#-kapalı-kaynak-ticari-modeller)
3. [Uç Nokta (Edge AI) ve Gömülü Sistemler](#-uç-nokta-edge-ai-ve-gömülü-sistemler)
4. [Kuantalama (Quantization) ve Optimizasyon](#-kuantalama-ve-optimizasyon)
5. [Orkestrasyon ve Çıkarım Motorları](#-orkestrasyon-ve-çıkarım-motorları)
6. [Örnek Uygulamalar](#-örnek-uygulamalar)
7. [Katkıda Bulunma](#-katkıda-bulunma)

---

## 🌐 Açık Kaynaklı Modeller

Ağırlıkları (weights) topluluğa açık olan ve yerel donanımlarda (on-premise) çalıştırılabilen temel (foundation) modellerin donanım/mimari matrisi.

| Model Ailesi | Geliştirici | Mimari Tipi | Parametre Seçenekleri | Bağlam (Context) | Min. VRAM (4-bit/GGUF) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **[Llama 3 / 3.1](modeller/llama3.md)** | Meta | Dense Transformer | 8B, 70B, 400B | 8k - 128k | ~6 GB (8B için) |
| **[Mixtral](modeller/mixtral.md)** | Mistral AI | Sparse MoE (Uzmanların Karışımı) | 8x7B, 8x22B | 64k | ~24 GB (8x7B için) |
| **[Qwen 2.5](modeller/qwen2_5.md)** | Alibaba | Dense Transformer | 0.5B - 72B | 128k | ~4 GB (1.5B için) |
| **[DeepSeek-R1](modeller/deepseek_r1.md)** | DeepSeek | Seyrek MoE / Distilled | 1.5B - 671B | 128k | ~1.2 GB (1.5B için) |
| **[Command R / R+](modeller/command_r.md)** | Cohere | RAG ve Araç Odaklı | 35B, 104B | 128k | ~20 GB (35B için) |

> **💡 Mimari Not:** Mixtral gibi *MoE (Mixture of Experts)* modelleri, toplam parametre sayısı yüksek olsa da her token için (inference sırasında) sadece belirli "uzman" ağları aktif ettiğinden, aynı boyuttaki standart (Dense) bir modele göre çok daha hızlı çalışır ancak VRAM'de tüm modeli tutmak zorundadır.

---

## 🏢 Kapalı Kaynak (Ticari API) Modeller

Altyapı gereksinimi olmayan, doğrudan API çağrılarıyla sistemlere entegre edilen kapalı orkestrasyon sistemleri.

| Model | Geliştirici | Öne Çıkan Özellik (Edge) | Maksimum Bağlam |
| :--- | :--- | :--- | :--- |
| **GPT-4o** | OpenAI | Yüksek hızlı yerleşik çoklu modalite (Multimodal) | 128k |
| **Claude 3.5 Sonnet** | Anthropic | Üst düzey kodlama ve karmaşık mantıksal yürütme | 200k |
| **Gemini 1.5 Pro** | Google | Devasa bağlam penceresi ve veri analizi (Retrieval) | 1M - 2M |

---

## 📱 Uç Nokta (Edge AI) ve Gömülü Sistemler

Otonom sistemlerde, robotik kontrol birimlerinde ve mobil cihazlarda (Raspberry Pi, Jetson Nano vb.) yerel olarak çalıştırılmak üzere damıtılmış (distilled) modeller.

| Model | Boyut | Optimizasyon Odağı | Hedef Donanım |
| :--- | :--- | :--- | :--- |
| **[Phi-3 / Phi-4](modeller/phi.md)** | 3.8B - 14B | Mantıksal yürütme (Yüksek kaliteli sentetik veri) | Mobil CPU'lar, Edge GPU'lar |
| **[Gemma 2](modeller/gemma2.md)** | 2B / 9B | Uç cihazlarda hafif asistan görevleri | Yerel PC, IoT Cihazları |
| **Qwen Mobile** | 0.5B - 1.5B | Düşük gecikmeli robotik komut işleme (Python/C++) | Raspberry Pi, RK3588 |

---

## 🛠️ Kuantalama (Quantization) ve Optimizasyon

Modelleri standart 16-bit (FP16) yerine daha düşük hassasiyetle (4-bit, 8-bit) belleğe yükleyerek donanım maliyetini düşüren formatlar. 

| Format | Çıkarım Motoru | Öncelikli Kullanım Senaryosu |
| :--- | :--- | :--- |
| **[GGUF](kuantalama/gguf.md)** | llama.cpp (C/C++) | CPU / GPU Hibrit çalışma, Mac M-Serisi, Kısıtlı VRAM |
| **[AWQ / GPTQ](kuantalama/awq_gptq.md)** | vLLM / TensorRT | Salt GPU (VRAM'e sığan modeller), Yüksek verimli sunucular |
| **[EXL2](kuantalama/exl2.md)** | ExLlamaV2 | Yüksek hızlı yerel tüketici GPU'ları (Örn: RTX 3090 / 4090) |

---

## ⚙️ Orkestrasyon ve Çıkarım Motorları

Bir LLM'in ham model dosyasını (weights) alıp onu bir API'a veya sohbet arayüzüne dönüştüren sistemler. C++ tabanlı motorlar özellikle düşük seviye kontrol gerektiren otonom projeler için kritiktir.

*   **[llama.cpp](https://github.com/ggerganov/llama.cpp) ([Detaylı Rehber](orkestrasyon/llama_cpp.md)):** Saf C/C++ ile yazılmış, bağımlılıkları sıfıra indiren ve CPU optimizasyonu (Apple Metal, AVX) mükemmel olan motor.
*   **[vLLM](https://github.com/vllm-project/vllm) ([Detaylı Rehber](orkestrasyon/vllm.md)):** Python tabanlı, *PagedAttention* mimarisi sayesinde üretim (production) sunucularında saniyede binlerce token üretebilen yüksek verimli motor.
*   **[Ollama](https://github.com/ollama/ollama) ([Detaylı Rehber](orkestrasyon/ollama.md)):** Arka planda llama.cpp kullanan, Docker benzeri bir yapıyla tek komutta yerel model çalıştırmayı sağlayan araç.
*   **[TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) ([Detaylı Rehber](orkestrasyon/tensorrt_llm.md)):** NVIDIA'nın GPU tabanlı, Triton Inference Server entegrasyonuyla sunulan kurumsal düzeyde en yüksek performanslı çıkarım motoru.

---

## 💻 Örnek Uygulamalar

Yerel modelleri farklı motorlar ve API'lar ile koşturmak için hazır Python kod örnekleri:

*   **[llama_cpp_ornek.py](ornekler/llama_cpp_ornek.py):** `llama-cpp-python` kütüphanesi ile yerel GGUF formatındaki modellerden akışlı çıkarım.
*   **[ollama_ornek.py](ornekler/ollama_ornek.py):** Yerel Ollama API'si üzerinden akışlı sohbet çıkarımı.
*   **[vllm_ornek.py](ornekler/vllm_ornek.py):** `vLLM` kütüphanesi ile toplu (batch) çıkarım örneği.
*   **[deepseek_r1_ornek.py](ornekler/deepseek_r1_ornek.py):** DeepSeek-R1 akıl yürütme modelinin yerel çıkarımı ve yeşil renkli düşünme süreci terminal çıktısı.
*   **[ollama_sdk_ornek.py](ornekler/ollama_sdk_ornek.py):** Ollama API'si ile JSON Schema tabanlı yapılandırılmış çıktı (Structured Output) ve yerel Python fonksiyonlarını tetikleyen araç çağırma (Tool Calling) örneği.

---

## 🤝 Katkıda Bulunma

Bu külliyatı büyütmek için PR (Pull Request) göndermek isterseniz, lütfen eklediğiniz yeni modellerin **donanım testlerini (Minimum VRAM vb.)** ve **kuantalama uyumluluklarını** belirttiğinizden emin olun. Yeni model ekleme şablonu için `SABLON.md` dosyasına göz atabilirsiniz.

**İletişim & Sistem Mimarisi Tartışmaları:**  
[GitHub: @arch-yunus](https://github.com/arch-yunus)

---

<!-- ARAT-DYNAMICS-BRAND -->
<div align="center">

<h3>📚 Dil Modelleri Külliyatı — KÜLTÜR &amp; ARAŞTIRMA</h3>

<p>
  <i>Kültür, tarih ve düşünce mirasını teknolojiyle buluşturan araştırma projesi.</i>
</p>

<p>
  <a href="https://github.com/ARAT-DYNAMICS">
    <img src="https://img.shields.io/badge/ARAT_DYNAMICS-ENGINEERING-0B1F3A?style=for-the-badge" alt="Arat Dynamics Engineering" />
  </a>
  <a href="https://github.com/bahattinyunus/dil-modelleri-kulliyati#readme">
    <img src="https://img.shields.io/badge/PROJECT%20FOCUS-K%C3%9CLT%C3%9CR%20%26%20ARA%C5%9ETIRMA-C8102E?style=for-the-badge" alt="PROJECT FOCUS: KÜLTÜR & ARAŞTIRMA" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/OPEN_SOURCE-ARAT_DYNAMICS-1E293B?style=for-the-badge" alt="Open source by Arat Dynamics" />
  </a>
</p>

<p>
  <strong>Building What Comes Next</strong><br/>
  <sub>Tasarım &amp; Mühendislik: <a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a> &nbsp;·&nbsp; <a href="https://github.com/bahattinyunus"><strong>Bahattin Yunus ÇETİN</strong></a></sub>
</p>

<p>
  <sub><a href="https://github.com/bahattinyunus/dil-modelleri-kulliyati#readme">↑ Başa Dön</a></sub>
</p>

</div>
<!-- /ARAT-DYNAMICS-BRAND -->
