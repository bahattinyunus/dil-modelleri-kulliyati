#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
vLLM Kütüphanesi ile Toplu (Offline Batch) Çıkarım Örneği

Bu kod bloğu, vLLM kütüphanesini kullanarak birden fazla sorguyu (prompts) 
aynı anda (batch halinde) ve PagedAttention altyapısı sayesinde son derece 
hızlı bir şekilde işlemeyi gösterir.

Gereksinimler:
    pip install vllm

Kullanım:
    python vllm_ornek.py --model_id meta-llama/Meta-Llama-3-8B-Instruct
"""

import argparse
from vllm import LLM, SamplingParams

def run_batch_inference(model_id: str):
    # Modelden üretilecek çıktılar için parametreler
    sampling_params = SamplingParams(
        temperature=0.7, 
        top_p=0.9, 
        max_tokens=256
    )

    # İşlenecek toplu sorgular
    prompts = [
        "Türkiye'nin başkenti neresidir?",
        "Python programlama dilinin en önemli 3 özelliğini sırala.",
        "Kuantum fiziği ile klasik fizik arasındaki temel fark nedir?",
        "10 satırlık yaratıcı bir bilim kurgu hikayesi yaz."
    ]

    print(f"🔄 vLLM Modeli Yüklüyor: {model_id}")
    # vLLM motorunu başlatıyoruz.
    # GPU bellek yönetimi (gpu_memory_utilization) varsayılan olarak 0.90'dır.
    # Çoklu GPU için tensor_parallel_size parametresi eklenebilir.
    llm = LLM(
        model=model_id,
        gpu_memory_utilization=0.85,
        max_model_len=4096
    )

    print("\n🚀 Toplu çıkarım (batch inference) başlıyor...\n")
    outputs = llm.generate(prompts, sampling_params)

    # Sonuçları ekrana yazdıralım
    for output in outputs:
        prompt = output.prompt
        generated_text = output.outputs[0].text
        print(f"📥 Sorgu: {prompt}")
        print(f"📤 Yanıt: {generated_text.strip()}")
        print("-" * 50)

    print("✅ Toplu çıkarım tamamlandı.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="vLLM Batch Çıkarım Örneği")
    parser.add_argument(
        "--model_id", 
        type=str, 
        required=True, 
        help="Hugging Face model kimliği veya yerel dizin yolu"
    )
    
    args = parser.parse_args()
    
    try:
        run_batch_inference(args.model_id)
    except Exception as e:
        print(f"\n❌ Bir hata oluştu: {e}")
        print("vLLM'in sadece Linux üzerinde tam uyumlu çalıştığını ve CUDA destekli GPU gerektirdiğini unutmayın.")
