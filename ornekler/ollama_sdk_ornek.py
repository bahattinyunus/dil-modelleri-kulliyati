#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ollama ile Yapılandırılmış Çıktı (Structured Output) ve Araç Çağırma (Tool Calling) Örneği

Bu örnek uygulama, yerel Ollama API'sini kullanarak iki gelişmiş LLM özelliğini gösterir:
1.  **Yapılandırılmış Çıktı (Structured Output / JSON Schema):** Modelden rastgele metin
    yerine tam olarak belirlediğimiz bir JSON şemasına uyan veri üretmesini isteriz.
2.  **Araç Çağırma (Tool / Function Calling):** Modele kullanabileceği fonksiyonları (araçları)
    tanımlarız. Model, kullanıcı sorusuna göre bu araçları ne zaman ve hangi parametrelerle
    çağıracağını belirler.

Gereksinimler:
    - Ollama'nın yerel olarak çalışıyor olması (http://localhost:11434)
    - llama3 (veya qwen2.5, phi3, mistral vb.) modelinin indirilmiş olması
    - pip install requests

Not: Bu kod harici kütüphane bağımlılığını (ollama-python SDK gibi) minimumda tutmak
için standart HTTP istekleri (requests) üzerinden tasarlanmıştır. Bu sayede kod her ortamda
kolayca çalıştırılabilir.
"""

import json
import requests
import sys

# Varsayılan Ollama sunucu adresi ve model
OLLAMA_HOST = "http://localhost:11434"
DEFAULT_MODEL = "llama3"  # Araç çağırma ve JSON şeması destekleyen herhangi bir modern model


# --- 1. YAPIANDIRILMIŞ ÇIKTI (STRUCTURED OUTPUT) ÖRNEĞİ ---

def structured_output_demo(model: str, host: str):
    """
    Modelden belirlenen JSON Şemasına göre yapılandırılmış çıktı üretmesini sağlar.
    """
    print("\n==================================================")
    print("🤖 1. Yapılandırılmış Çıktı (Structured Output) Demosu")
    print("==================================================")
    
    url = f"{host}/api/chat"
    
    # Modelin üretmesini istediğimiz şema (JSON Schema formatında)
    json_schema = {
        "type": "object",
        "properties": {
            "kitap_adi": {"type": "string"},
            "yazar": {"type": "string"},
            "yayin_yili": {"type": "integer"},
            "tur": {"type": "string"},
            "ana_temalar": {
                "type": "array",
                "items": {"type": "string"}
            },
            "kisa_ozet": {"type": "string"}
        },
        "required": ["kitap_adi", "yazar", "yayin_yili", "tur", "ana_temalar", "kisa_ozet"]
    }
    
    prompt = "Dünya klasiklerinden 'Suç ve Ceza' kitabını analiz et ve bilgileri getir."
    
    payload = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "format": json_schema,  # Ollama'ya JSON Şemasını aktarıyoruz
        "stream": False,
        "options": {
            "temperature": 0.1  # Yapılandırılmış çıktılarda düşük sıcaklık önerilir
        }
    }
    
    print(f"Sorgu: '{prompt}'")
    print("Modelden JSON şemasına uygun veri üretmesi bekleniyor...")
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        
        result = response.json()
        response_content = result["message"]["content"]
        
        # Gelen veriyi güzelce yazdır
        parsed_json = json.loads(response_content)
        print("\n✅ Modelden Gelen Yapılandırılmış Yanıt (JSON):")
        print(json.dumps(parsed_json, indent=4, ensure_ascii=False))
        
    except requests.exceptions.ConnectionError:
        print(f"\n❌ Hata: Ollama servisine bağlanılamadı ({host})!")
    except Exception as e:
        print(f"\n❌ Bir hata oluştu: {e}")


# --- 2. ARAÇ ÇAĞIRMA (TOOL / FUNCTION CALLING) ÖRNEĞİ ---

# Modele tanıtacağımız örnek "yerel araç" (python fonksiyonu)
def get_weather(location: str, unit: str = "celsius") -> str:
    """Belirtilen konumun hava durumunu sorgular (Simüle edilmiş veri)."""
    # Gerçek senaryoda burası bir dış API'ye istek atacaktı
    loc_lower = location.lower()
    if "istanbul" in loc_lower:
        return json.dumps({"location": location, "temperature": "24", "unit": unit, "condition": "Güneşli"})
    elif "ankara" in loc_lower:
        return json.dumps({"location": location, "temperature": "18", "unit": unit, "condition": "Parçalı Bulutlu"})
    elif "izmir" in loc_lower:
        return json.dumps({"location": location, "temperature": "29", "unit": unit, "condition": "Sıcak"})
    else:
        return json.dumps({"location": location, "temperature": "15", "unit": unit, "condition": "Bilinmiyor"})


def tool_calling_demo(model: str, host: str):
    """
    Modele kullanabileceği fonksiyonları (araçları) sunar ve modelin karar verme
    sürecini simüle eder.
    """
    print("\n==================================================")
    print("🛠️ 2. Araç Çağırma (Tool Calling) Demosu")
    print("==================================================")
    
    url = f"{host}/api/chat"
    
    # Modele araçları tanımlıyoruz (OpenAI/Ollama Tool şeması formatında)
    tools = [
        {
            "type": "function",
            "function": {
                "name": "get_weather",
                "description": "Belirli bir şehrin veya konumun anlık hava durumunu sorgular.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "location": {
                            "type": "string",
                            "description": "Hava durumu öğrenilmek istenen şehir, örn. İstanbul"
                        },
                        "unit": {
                            "type": "string",
                            "enum": ["celsius", "fahrenheit"],
                            "description": "Sıcaklık birimi"
                        }
                    },
                    "required": ["location"]
                }
            }
        }
    ]
    
    user_prompt = "İzmir'de bugün hava nasıl? Sıcaklık derecesini öğrenebilir misin?"
    messages = [{"role": "user", "content": user_prompt}]
    
    payload = {
        "model": model,
        "messages": messages,
        "tools": tools,  # Araçları modele gönderiyoruz
        "stream": False
    }
    
    print(f"Kullanıcı İstemi: '{user_prompt}'")
    print("Model analiz ediyor ve araç çağrısı kararı alıyor...")
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        
        result = response.json()
        message = result["message"]
        
        # Modelin bir aracı çağırıp çağırmadığını kontrol edelim
        if "tool_calls" in message:
            print("\n🎯 Model bir araç çağırma kararı aldı!")
            
            for tool_call in message["tool_calls"]:
                func_name = tool_call["function"]["name"]
                func_args = tool_call["function"]["arguments"]
                
                print(f"  -> Çağrılacak Fonksiyon: '{func_name}'")
                print(f"  -> Modelden Gelen Parametreler: {json.dumps(func_args)}")
                
                # Fonksiyonu python tarafında çalıştıralım
                if func_name == "get_weather":
                    location = func_args.get("location")
                    unit = func_args.get("unit", "celsius")
                    
                    # Fonksiyonu çalıştırıp sonucu al
                    tool_result = get_weather(location, unit)
                    print(f"  -> Fonksiyon Sonucu (API Çıktısı): {tool_result}")
                    
                    # Şimdi bu sonucu modele geri göndererek nihai yanıtını oluşturmasını isteyeceğiz
                    # 1. İlk kullanıcı mesajını ve modelin tool call kararını geçmişe ekle
                    messages.append(message)
                    
                    # 2. Fonksiyon sonucunu ekle (role: tool olmalı)
                    messages.append({
                        "role": "tool",
                        "content": tool_result
                    })
                    
                    print("\n🔄 Fonksiyon çıktısı modele geri gönderiliyor...")
                    
                    # Modele nihai yanıtı vermesi için istek at
                    final_payload = {
                        "model": model,
                        "messages": messages,
                        "stream": False
                    }
                    
                    final_res = requests.post(url, json=final_payload)
                    final_res.raise_for_status()
                    
                    final_result = final_res.json()
                    print("\n💡 Modelin Nihai Yanıtı:")
                    print(final_result["message"]["content"])
        else:
            print("\nℹ️ Model herhangi bir araç çağırmadı. Doğrudan yanıt verdi:")
            print(message["content"])
            
    except requests.exceptions.ConnectionError:
        print(f"\n❌ Hata: Ollama servisine bağlanılamadı ({host})!")
    except Exception as e:
        print(f"\n❌ Bir hata oluştu: {e}")


if __name__ == "__main__":
    # Parametreleri yönetelim
    import argparse
    parser = argparse.ArgumentParser(description="Ollama Yapılandırılmış Çıktı ve Fonksiyon Çağırma Demosu")
    parser.add_argument(
        "--model", 
        type=str, 
        default=DEFAULT_MODEL, 
        help=f"Ollama üzerindeki model adı (Varsayılan: {DEFAULT_MODEL})"
    )
    parser.add_argument(
        "--host", 
        type=str, 
        default=OLLAMA_HOST, 
        help=f"Ollama servis adresi (Varsayılan: {OLLAMA_HOST})"
    )
    
    args = parser.parse_args()
    
    print("🚀 Ollama Gelişmiş Özellikler Testi Başlatılıyor...")
    print(f"Hedef Sunucu: {args.host}")
    print(f"Hedef Model: {args.model}")
    
    # Demoları çalıştır
    structured_output_demo(args.model, args.host)
    tool_calling_demo(args.model, args.host)
