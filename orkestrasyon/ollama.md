# 🦙 Ollama Orkestrasyon Rehberi

**Ollama**, büyük dil modellerini (LLM) yerel bilgisayarınızda (Windows, macOS ve Linux) çalıştırmayı, yönetmeyi ve dağıtmayı son derece basit hale getiren, arka planda **llama.cpp** motorunu kullanan açık kaynaklı bir paketleme ve orkestrasyon aracıdır.

Docker benzeri komut satırı arayüzü sayesinde, tek bir komutla en popüler modelleri indirebilir ve yerelinizde OpenAI uyumlu bir API sunucusu olarak çalıştırabilirsiniz.

---

## 💻 Kurulum ve Başlatma

Ollama'yı işletim sisteminize uygun olarak [ollama.com](https://ollama.com) üzerinden indirebilirsiniz. Kurulum tamamlandıktan sonra arka planda servis olarak çalışmaya başlar ve varsayılan olarak **`http://localhost:11434`** portunu dinler.

### Çevre Değişkenleri (Environment Variables)

Ollama'nın çalışma davranışını değiştirmek için işletim sisteminizde tanımlayabileceğiniz önemli parametreler:

*   `OLLAMA_HOST`: Sunucunun dinleyeceği adres (Örn: `0.0.0.0:11434` yapılarak ağdaki diğer cihazların erişimi açılabilir).
*   `OLLAMA_MODELS`: İndirilen modellerin kaydedileceği dizin yolu.
*   `OLLAMA_NUM_PARALLEL`: Aynı anda işlenebilecek eşzamanlı istek sayısı (Varsayılan: 1).
*   `OLLAMA_MAX_LOADED_MODELS`: Bellekte aynı anda tutulabilecek maksimum model sayısı.

---

## 🛠️ Ollama Komut Satırı (CLI) Kullanımı

| Komut | Açıklama | Örnek |
| :--- | :--- | :--- |
| `ollama run <model>` | Modeli indirir (yoksa) ve etkileşimli terminali başlatır. | `ollama run llama3` |
| `ollama pull <model>` | Modeli kütüphaneden yerel diske indirir. | `ollama pull deepseek-r1:8b` |
| `ollama rm <model>` | Yerel diske indirilmiş bir modeli siler. | `ollama rm phi3` |
| `ollama list` | Yerelde kurulu olan tüm modelleri listeler. | `ollama list` |
| `ollama show <model>` | Modelin parametre, lisans ve mimari detaylarını gösterir. | `ollama show gemma2` |
| `ollama create <yeni_ad> -f <Modelfile>` | `Modelfile` kullanarak özel bir model oluşturur. | `ollama create benim-modelim -f ./Modelfile` |

---

## 📝 Modelfile ile Özel Model Oluşturma

Ollama, modellerin davranışlarını (Sistem Talimatı, Parametreler vb.) özelleştirmek için `Modelfile` adında bir yapılandırma dosyası kullanır.

### Örnek Bir Modelfile İçeriği

```dockerfile
# 1. Temel Alınacak Model (Ollama kütüphanesinden veya yerel GGUF dosyasından)
FROM llama3

# 2. Çıkarım Parametrelerini Ayarla
PARAMETER temperature 0.3
PARAMETER num_ctx 8192

# 3. Sistem Rolünü Belirle
SYSTEM """
Sen sadece teknik konulara cevap veren, son derece net ve profesyonel bir yazılım mimarı asistanısın. 
Gereksiz açıklamalardan kaçın ve Türkçe cevap ver.
"""
```

Bu dosyayı kaydettikten sonra terminalden şu komutla yeni modeli derleyebilirsiniz:
```bash
ollama create yazilim-mimari -f ./Modelfile
```

---

## ⚡ API Servisi Olarak Kullanım

Ollama ayağa kalktığında otomatik olarak HTTP REST API sunar. Bu API'ler üzerinden modellerle programatik olarak etkileşime geçebilirsiniz.

### 1. Sohbet Çıkarımı (Chat Completion - `/api/chat`)

```bash
curl http://localhost:11434/api/chat -d '{
  "model": "deepseek-r1:8b",
  "messages": [
    { "role": "user", "content": "10'a kadar say." }
  ],
  "stream": false
}'
```

### 2. Metin Gömme (Embeddings - `/api/embed`)

RAG uygulamalarında metinleri vektörlere dönüştürmek için kullanılır:

```bash
curl http://localhost:11434/api/embed -d '{
  "model": "nomic-embed-text",
  "input": "Yapay zeka sistemleri yerel donanımda çalışıyor."
}'
```
