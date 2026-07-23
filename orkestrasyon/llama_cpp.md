# ⚙️ llama.cpp Orkestrasyon Rehberi

**llama.cpp**, Georgi Gerganov tarafından geliştirilen, C/C++ ile sıfırdan yazılmış saf, bağımlılıksız bir LLM çıkarım (inference) motorudur. Amacı, dil modellerini çok geniş yelpazedeki donanımlarda sıfır kurulum karmaşasıyla ve en üstün CPU/GPU optimizasyonlarıyla çalıştırmaktır.

---

## 🛠️ Kurulum ve Farklı Donanımlara Göre Derleme

llama.cpp'nin performansı, doğru derleme parametrelerinin seçilmesine doğrudan bağlıdır.

### 1. CUDA (NVIDIA GPU'lar) ile Derleme
NVIDIA ekran kartlarındaki CUDA çekirdeklerini ve Tensor Core yapılarını kullanmak için:
```bash
git clone https://github.com/ggerganov/llama.cpp
cd llama.cpp
cmake -B build -DGGML_CUDA=ON
cmake --build build --config Release
```

### 2. Metal (Apple Silicon M1/M2/M3) ile Derleme
Apple Mac bilgisayarlarda yerleşik olarak GPU hızlandırması (Metal API) otomatik olarak etkindir. Sadece standart derleme yapılması yeterlidir:
```bash
cmake -B build
cmake --build build --config Release
```

---

## 🚀 CLI (Komut Satırı) Kullanımı ve Kritik Parametreler

Model çalıştırmak için derleme sonrasında oluşan `llama-cli` aracı kullanılır.

```bash
# Örnek çalıştırma komutu (NVIDIA GPU hızlandırmalı)
./build/bin/Release/llama-cli \
    -m models/llama-3-8b-q4_k_m.gguf \
    -p "Yapay zeka nedir?" \
    -ngl 33 \
    -c 4096 \
    -t 8
```

### Kritik Parametreler ve Açıklamaları

*   `-m / --model <yol>`: Çalıştırılacak `.gguf` dosyasının yolu.
*   `-ngl / --n-gpu-layers <sayı>`: **En Kritik Ayar**. Modelin kaç katmanının GPU'ya aktarılacağını belirtir. 
    *   `0` ise model tamamen CPU üzerinde çalışır.
    *   Örneğin Llama 3 8B modelinde 33 katman vardır. `-ngl 33` yapıldığında model tamamen GPU (VRAM) içerisine yüklenir ve maksimum hız elde edilir. VRAM kısıtlıysa bu sayı düşürülmelidir.
*   `-c / --ctx-size <sayı>`: Bağlam penceresi (context window) boyutu. Varsayılan genellikle 512 tokendir, ancak uzun sohbetler için `-c 4096` veya `-c 8192` olarak güncellenmelidir.
*   `-t / --threads <sayı>`: CPU çıkarımında kullanılacak thread sayısı. Fiziksel çekirdek sayısına eşitlenmelidir (Hyper-threading çekirdekleri dahil edilmemelidir).

---

## 🌐 llama.cpp'yi API Sunucusu Olarak Çalıştırma

llama.cpp içerisinde yerleşik bir HTTP sunucusu barındırır. Bu sunucu OpenAI API formatıyla uyumludur, böylece mevcut OpenAI kütüphanelerinizle yerel modeli kullanabilirsiniz.

```bash
./build/bin/Release/llama-server \
    -m models/llama-3-8b-q4_k_m.gguf \
    -ngl 33 \
    -c 8192 \
    --host 0.0.0.0 \
    --port 8080
```

Sunucu ayağa kalktıktan sonra `http://localhost:8080/v1/chat/completions` uç noktasına standart istekler gönderebilirsiniz.

---

## 🐍 Programlama Dili Bağlantıları (Bindings)

llama.cpp'yi doğrudan Python, Node.js veya Go projelerinize entegre edebilirsiniz:

*   **Python:** [llama-cpp-python](https://github.com/abetlen/llama-cpp-python) (`pip install llama-cpp-python`)
*   **Go:** [go-llama.cpp](https://github.com/go-skynet/go-llama.cpp)
*   **Node.js:** [node-llama-cpp](https://github.com/withcushion/node-llama-cpp)
