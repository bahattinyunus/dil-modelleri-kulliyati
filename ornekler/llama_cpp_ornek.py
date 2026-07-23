#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
llama-cpp-python Kütüphanesi ile Yerel GGUF Modelinden Çıkarım Örneği

Bu kod bloğu, bilgisayarınızda yerel olarak bulunan bir .gguf formatındaki 
modeli yükler ve akışlı (streaming) olarak terminale yanıt yazdırır.

Gereksinimler:
    pip install llama-cpp-python

Kullanım:
    python llama_cpp_ornek.py --model_path /yol/model.gguf
"""

import argparse
from llama_cpp import Llama

def run_inference(model_path: str, prompt: str):
    print(f"🔄 Model yükleniyor: {model_path}")
    
    # Llama sınıfını başlatarak modeli yükleyelim.
    # GPU hızlandırması için n_gpu_layers parametresi kritik önem taşır.
    llm = Llama(
        model_path=model_path,
        n_ctx=2048,             # Bağlam penceresi uzunluğu
        n_threads=4,            # CPU çıkarımı için kullanılacak çekirdek sayısı
        n_gpu_layers=33,        # Model katmanlarının GPU'ya aktarılması (0: Sadece CPU, -1 veya model katman sayısı: Tam GPU)
    )
    
    print("\n🚀 Çıkarım başlatılıyor...\n")
    print(f"Soru: {prompt}\n")
    print("Cevap: ", end="", flush=True)
    
    # Akışlı (streaming) çıktı üretimi
    stream = llm.create_chat_completion(
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        stream=True,
        temperature=0.7,
        max_tokens=512
    )
    
    # Gelen tokenleri anlık olarak ekrana yazdıralım
    for chunk in stream:
        delta = chunk["choices"][0]["delta"]
        if "content" in delta:
            print(delta["content"], end="", flush=True)
    print("\n\n✅ İşlem tamamlandı.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="llama-cpp-python Çıkarım Örneği")
    parser.add_argument(
        "--model_path", 
        type=str, 
        required=True, 
        help="Yerel .gguf model dosyasının yolu"
    )
    parser.add_argument(
        "--prompt", 
        type=str, 
        default="Büyük Dil Modelleri (LLM) nasıl çalışır? Kısaca açıkla.", 
        help="Modelin yanıtlamasını istediğiniz soru"
    )
    
    args = parser.parse_args()
    
    # Basit bir deneme
    try:
        run_inference(args.model_path, args.prompt)
    except Exception as e:
        print(f"\n❌ Bir hata oluştu: {e}")
        print("Lütfen model yolunun ve bağımlılıkların doğru kurulduğunu kontrol edin.")
