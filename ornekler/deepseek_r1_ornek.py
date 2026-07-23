#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ollama ve DeepSeek-R1 ile Yerel Akıl Yürütme (Reasoning) Örneği

Bu kod bloğu, yerel olarak çalışan Ollama sunucusu (http://localhost:11434) üzerindeki
DeepSeek-R1 modelinden akışlı (streaming) olarak yanıt alır. Çıkarım sırasında modelin
düşünme sürecini (<think>...</think> etiketleri arası) tespit eder ve terminalde 
farklı renkte (yeşil) yazdırarak nihai yanıttan görsel olarak ayırır.

Gereksinimler:
    - Bilgisayarınızda Ollama'nın kurulu ve çalışıyor olması (https://ollama.com)
    - DeepSeek-R1 modelinin indirilmiş olması (Örn: ollama run deepseek-r1:8b veya 1.5b)
    - pip install requests

Kullanım:
    python deepseek_r1_ornek.py --model deepseek-r1:8b
"""

import argparse
import json
import requests
import sys

def stream_reasoning(model: str, prompt: str, host: str):
    url = f"{host}/api/chat"
    
    payload = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "options": {
            "temperature": 0.6  # Akıl yürütme için önerilen sıcaklık değeri
        },
        "stream": True
    }
    
    print(f"🔄 Ollama üzerinden '{model}' modeline bağlanılıyor...")
    print(f"Sorgu: {prompt}\n")
    
    try:
        response = requests.post(url, json=payload, stream=True)
        response.raise_for_status()
        
        # Akış işleme değişkenleri
        buffer = ""
        in_thinking = False
        
        # ANSI Renk Kodları (Terminal renklendirme için)
        COLOR_GREEN = "\033[92m"  # Düşünme süreci yeşil renkle yazdırılacak
        COLOR_RESET = "\033[0m"   # Varsayılan terminal rengi
        
        for line in response.iter_lines():
            if not line:
                continue
                
            chunk = json.loads(line.decode("utf-8"))
            if "message" in chunk and "content" in chunk["message"]:
                token = chunk["message"]["content"]
                buffer += token
                
                if not in_thinking:
                    # Düşünme etiketinin başlangıcı tespiti
                    if "<think>" in buffer:
                        before, after = buffer.split("<think>", 1)
                        if before:
                            sys.stdout.write(before)
                        sys.stdout.write(f"\n{COLOR_GREEN}🔍 [Düşünme Süreci]\n")
                        if after:
                            sys.stdout.write(after)
                        sys.stdout.flush()
                        in_thinking = True
                        buffer = ""
                    # Kısmi eşleşme durumu (örn: '<th' gelirse bekle)
                    elif any("<think>".startswith(buffer[i:]) for i in range(len(buffer))):
                        pass
                    else:
                        sys.stdout.write(buffer)
                        sys.stdout.flush()
                        buffer = ""
                else:
                    # Düşünme etiketinin bitişi tespiti
                    if "</think>" in buffer:
                        before, after = buffer.split("</think>", 1)
                        if before:
                            sys.stdout.write(before)
                        sys.stdout.write(f"{COLOR_RESET}\n\n💡 [Yanıt]\n")
                        if after:
                            sys.stdout.write(after)
                        sys.stdout.flush()
                        in_thinking = False
                        buffer = ""
                    # Kısmi eşleşme durumu (örn: '</thi' gelirse bekle)
                    elif any("</think>".startswith(buffer[i:]) for i in range(len(buffer))):
                        pass
                    else:
                        sys.stdout.write(buffer)
                        sys.stdout.flush()
                        buffer = ""
                        
        # Akış bittiğinde bufferda kalan bir şey varsa yazdır
        if buffer:
            sys.stdout.write(buffer)
        
        # Renklerin sıfırlandığından emin ol
        sys.stdout.write(COLOR_RESET)
        sys.stdout.write("\n\n✅ İşlem tamamlandı.\n")
        sys.stdout.flush()
        
    except requests.exceptions.ConnectionError:
        print(f"\n❌ Hata: Ollama servisine bağlanılamadı ({host})!")
        print("Lütfen Ollama'nın arka planda açık olduğundan emin olun (ollama serve).")
    except Exception as e:
        print(f"\n❌ Bir hata oluştu: {e}")

if __name__ == "__main__":
    # Terminalde renklerin Windows sistemlerde de çalışabilmesi için os modülünü kontrol edelim
    # Windows 10+ cmd/powershell üzerinde ANSI kodlarını aktifleştirme (gerekirse)
    if sys.platform == "win32":
        try:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
        except Exception:
            pass

    parser = argparse.ArgumentParser(description="DeepSeek-R1 Akışlı Çıkarım Örneği")
    parser.add_argument(
        "--model", 
        type=str, 
        default="deepseek-r1:8b", 
        help="Ollama üzerindeki model adı (Örn: deepseek-r1:1.5b, deepseek-r1:8b)"
    )
    parser.add_argument(
        "--prompt", 
        type=str, 
        default="Gökyüzü neden mavidir? Basitçe akıl yürüterek açıkla.", 
        help="Modelin yanıtlamasını istediğiniz soru"
    )
    parser.add_argument(
        "--host", 
        type=str, 
        default="http://localhost:11434", 
        help="Ollama servis adresi"
    )
    
    args = parser.parse_args()
    stream_reasoning(args.model, args.prompt, args.host)
