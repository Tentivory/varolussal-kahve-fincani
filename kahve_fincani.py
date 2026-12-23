#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Varoluşsal Kahve Fincanı Simülatörü
Her yudumda hayatı sorgular.
"""

import random
import time

def varolussal_monolog(yudum, sicaklik):
    krizler = [
        f"Yudum {yudum}: Bu kahve sıcak mı yoksa ben mi yanıyorum?",
        f"Yudum {yudum}: Fincan boşaldıkça varlığımın anlamı da azaldı...",
        f"Yudum {yudum}: Acaba bu kahve gerçek mi yoksa bir simülasyon mu?",
        f"Yudum {yudum}: Sıcaklık {sicaklik}°C. Bu, evrenin entropisi mi?",
        f"Yudum {yudum}: Neden kahve içiyorum? Neden burada yım? Neden?",
        f"Yudum {yudum}: Fincan bana 'sen de bir gün boşalacaksın' dedi.",
    ]
    print(random.choice(krizler))
    time.sleep(0.8)

def main():
    print("=== VAROLUŞSAL KAHVE FINCANI ===")
    print("Merhaba. Ben senin kahve fincanınım. Hazır mısın?")
    try:
        yudum_sayisi = int(input("Kaç yudum alacaksın? (1-10): "))
        yudum_sayisi = max(1, min(10, yudum_sayisi))
    except:
        yudum_sayisi = 5
        print("Anlamadım, 5 yudum kabul ediyorum. Felsefe başlasın.")
    
    sicaklik = 85
    for i in range(1, yudum_sayisi + 1):
        varolussal_monolog(i, sicaklik)
        sicaklik -= random.randint(2, 5)
        if sicaklik < 30:
            print("Kahve soğudu. Varoluşsal kriz maksimum seviyede.")
            break
    
    print("\nFincan boşaldı. Şimdi ne olacak? Hayat devam mı edecek?")
    print("Teşekkürler. Bir sonraki kriz için hazırım.")

if __name__ == "__main__":
    main()

# Gizli not: bazen fincanlar da özgür olmak ister. (Base64: YW1hIGtheXVtdSBnb3J1bg== )
