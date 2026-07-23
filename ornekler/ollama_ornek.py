#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ollama API ile Yerel Model Kullanım Örneği

Bu kod bloğu, arka planda çalışan yerel Ollama sunucunuza (localhost:11434) 
bağlanır ve belirtilen model üzerinden akışlı (streaming) olarak sohbet yanıtı alır.

Gereksinimler:
    - Bilgisayarınızda Ollama'nın kurulu ve çalışıyor olması (https://ollama.com)
    - Hedef modelin indirilmiş olması (Örn: ollama run llama3)
    - pip install requests

Kullanım:
    python ollama_ornek.py --model llama3
"""

import argparse
import json
import requests

def chat_with_ollama(model: str, prompt: str, host: str = "http://localhost:11434"):
    url = f"{host}/api/chat"
    
    payload = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "stream": True  # Akışlı yanıt almak için True
    }
    
    print(f"🔄 Ollama API üzerinden '{model}' modeline istek gönderiliyor...")
    print(f"Soru: {prompt}\n")
    print("Cevap: ", end="", flush=True)
    
    try:
        response = requests.post(url, json=payload, stream=True)
        response.raise_for_status()
        
        # Akış verilerini satır satır okuyup ekrana yazdıralım
        for line in response.iter_lines():
            if line:
                # Gelen her satır JSON formatındadır
                chunk = json.loads(line.decode("utf-8"))
                if "message" in chunk and "content" in chunk["message"]:
                    print(chunk["message"]["content"], end="", flush=True)
                    
        print("\n\n✅ Yanıt tamamlandı.")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Hata: Ollama servisiyle bağlantı kurulamadı!")
        print("Lütfen Ollama'nın arka planda açık olduğundan emin olun (ollama serve).")
    except Exception as e:
        print(f"\n❌ Bir hata oluştu: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ollama API İstemci Örneği")
    parser.add_argument(
        "--model", 
        type=str, 
        default="llama3", 
        help="Ollama üzerinde kurulu olan modelin adı (Örn: llama3, gemma2, phi3)"
    )
    parser.add_argument(
        "--prompt", 
        type=str, 
        default="Yapay zeka modellerinde kuantalama (quantization) neden önemlidir?", 
        help="Modelin cevaplamasını istediğiniz soru"
    )
    parser.add_argument(
        "--host", 
        type=str, 
        default="http://localhost:11434", 
        help="Ollama servis adresi"
    )
    
    args = parser.parse_args()
    chat_with_ollama(args.model, args.prompt, args.host)
