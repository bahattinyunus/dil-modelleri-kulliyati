# 🌀 Mixtral (MoE - Mixture of Experts) Model Ailesi

Mistral AI tarafından geliştirilen Mixtral 8x7B ve Mixtral 8x22B, **Sparse Mixture of Experts (Seyrek Uzmanlar Karışımı)** mimarisini açık kaynak dünyasında popülerleştiren öncü modellerdir.

---

## 🏗️ Mimari Özellikler

*   **Geliştirici:** Mistral AI
*   **Mimari:** Sparse Mixture of Experts (MoE).
    *   Klasik dense modeldeki Feed-Forward Network (FFN) katmanları yerine, paralel çalışan bağımsız "uzman" (expert) FFN ağları barındırır.
    *   Bir **Yönlendirici (Router)** ağ, her token için en uygun uzmanları seçer.
*   **Aktif Parametre Mekanizması:**
    *   **Mixtral 8x7B:** Toplam ~46.7 Milyar parametreye sahiptir. Ancak her token için çıkarım (inference) sırasında sadece 2 uzman aktif edilir. Bu sayede aktif parametre sayısı **~12.9 Milyar** olur.
    *   **Mixtral 8x22B:** Toplam ~141 Milyar parametreye sahiptir. Çıkarım sırasında 2 uzman aktif edildiğinde aktif parametre sayısı **~39 Milyar** olur.
*   **Avantajı:** 47B veya 141B parametrelik bir modelin sunduğu yüksek zeka kapasitesini, sırasıyla 13B veya 39B parametrelik bir modelin çıkarım hızıyla (TFLOPs) sunar.
*   **Dezavantajı:** Çıkarım hızlı olsa da, tüm model ağırlıklarının (tüm uzmanların) VRAM/bellek üzerinde tutulması gerekir. Bu yüzden bellek gereksinimi yüksektir.
*   **Bağlam Penceresi (Context Window):** 32k - 64k token.

---

## 💻 Donanım Gereksinimleri Matrisi

Aşağıdaki değerler modelin sadece bellekte kapladığı alanı ifade eder.

| Model | Format / Kuantalama | Toplam Parametre | Aktif Parametre | Min. VRAM (Model) | Önerilen VRAM |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Mixtral 8x7B** | FP16 (16-bit) | ~46.7B | ~12.9B | ~92 GB | 100 GB+ (A100) |
| **Mixtral 8x7B** | Q8_0 (8-bit GGUF) | ~46.7B | ~12.9B | ~48 GB | 56 GB (2x RTX 3090/4090) |
| **Mixtral 8x7B** | Q4_K_M (4-bit GGUF) | ~46.7B | ~12.9B | ~26 GB | 32 GB (RTX 3090/4090 + CPU) |
| **Mixtral 8x22B** | FP16 (16-bit) | ~141B | ~39B | ~280 GB | 320 GB+ (4x A100 80GB) |
| **Mixtral 8x22B** | Q4_K_M (4-bit GGUF) | ~141B | ~39B | ~86 GB | 96 GB+ (Mac Studio 128GB) |

---

## 💡 MoE Çalışma Prensibi ve Optimizasyon

MoE modellerinin bellek yerleşimi standart modellere göre farklılık gösterir.

1.  **Uzman Bölümlemesi (Expert Parallelism):** Çoklu GPU kurulumlarında, uzmanlar farklı GPU'lara dağıtılabilir. Örneğin vLLM veya Hugging Face Accelerate, yönlendiricinin seçtiği uzmanları farklı GPU'larda paralel olarak koşturabilir.
2.  **Bellek Hızı Darboğazı:** MoE modelleri her adımda uzmanlar arası geçiş yaptığı için GPU'lar arası veri transfer hızına karşı çok hassastır. Dolayısıyla PCIe bant genişliği veya NVLink bağlantısı olmayan çoklu GPU sistemlerinde hız düşüşü yaşanabilir.
3.  **CPU Offloading:** GGUF formatında Mixtral çalıştırılırken bazı uzmanlar CPU'ya atılabilir (offload), ancak bu durum yönlendirici sürekli CPU ve GPU arasında token yönlendireceği için çıkarım hızını (token/s) dramatik şekilde düşürür. MoE modellerinin tamamen VRAM içinde tutulması şiddetle önerilir.
