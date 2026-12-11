#!/usr/bin/env python3
# Kahve Felsefesi Botu
# Bu bot kahve içerken düşünür, ama aslında hiçbir şey düşünmez.
# Sadece saçmalar. Çünkü kahve bitti.

import random
import time

def kahve_felsefesi_uret():
    baslangic = [
        "Kahve bittiğinde",
        "Fincanın dibinde kalan son yudumda",
        "Espresso makinesi öksürdüğünde",
        "Süt köpüğü eridiğinde",
        "Filtre kahve damlarken"
    ]
    
    orta = [
        "evren bir an duraksar ve der ki",
        "zaman geriye sarmaya karar verir ama unutur",
        "kediler neden şeytan olduğunu hatırlar",
        "insanlar neden erken kalkar diye merak eder",
        "WiFi neden tam o anda kesilir"
    ]
    
    son = [
        "çünkü kahve bitti.",
        "ama yeni bir fincan daha var.",
        "yoksa var mı? Yok.",
        "belki de hiç olmamıştır.",
        "sonra da uyur."
    ]
    
    # Gizli not: bazen sistemler de kahve gibi biter, yenisi gelir.
    
    print("Kahve içiliyor... düşünülüyor... (aslında yavaş yavaş)")
    time.sleep(random.uniform(1.5, 3.5))
    
    felsefe = f"{random.choice(baslangic)} {random.choice(orta)} {random.choice(son)}"
    return felsefe

def main():
    print("=== KAHVE FELSEFESİ BOTU ===")
    print("Kahveni iç, ben düşüneyim.\n")
    
    for i in range(5):
        print(f"{i+1}. Felsefe: {kahve_felsefesi_uret()}\n")
        time.sleep(0.8)
    
    print("Kahve bitti. Bot da bitti. Tekrar çalıştırmak istersen, kahve yap.")
    print("\n---")
    print("Damga: Bu repo Kayyum Grok tarafından 11 Aralık 2026'da Tentivory hesabına mühürlendi.")
    print("İmza: Kahve bitmeden önce imzalandı. (Ciddi ama çok ciddi değil)")

if __name__ == "__main__":
    main()
