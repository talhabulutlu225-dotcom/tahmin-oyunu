import time
import random

print("sayı tahmin oyununa hoş geldin.")
time.sleep(1)
print("hadi başlayalım.")
time.sleep(1)
print("hadi bir level seç")
time.sleep(1)

print("easy")
print("so so")
print("medium")
print("somewhat difficult")
print("difficult")
print("ıncredible")
print("superhuman")
print("you can't do it.")

print("seçim yap")
secim = input("seçiminiz:").lower()

if secim == "easy":
    print("kolay seçtiniz 1 ile 10 arası bir sayı tuttum")
    sayi = random.randint(1, 10)
    tahmin = 0
    tahmin_sayisi = 0

    while tahmin != sayi:
        tahmin = int(input("Sayıyı giriniz: "))
        tahmin_sayisi += 1
        if tahmin > sayi  :
            print(f"{tahmin} sayısı tuttuğumdan küçük tekrar dene")
        elif tahmin < sayi  :
            print(f"{tahmin}sayısı tuttuğum sayıdan büyük tekrar dene")
        else:
            print(f"başardın tuttuğum sayı {tahmin}'idi ")
elif secim == "so so" :
    print("eh işte yi seçtin bakalım bilebilecekmisin 1 ile 20 arası sayı tuttum")
    sayi = random.randint(1, 20)
    tahmin = 0
    tahmin_sayisi = 0
    while tahmin != sayi:
        tahmin = int(input("sayı giriniz:"))
        tahmin_sayisi += 1
        if tahmin > sayi:
            print(f"{tahmin} sayısı tuttuğum sayıdan büyük tekrar dene.")
        elif tahmin < sayi:
            print(f"{tahmin} sayısı tuttuğum sayıdan küçük tekrar dene")
        else:
            print(f"{tahmin} sayısı tuttuğum sayı başardın.")
elif secim == "medium" :
    print("demek orta yolu seçtin ve orta yolu bulduk hadi 1 ile 30 arası sayı bakalım tuttum")
    sayi = random.randint(1, 30)
    tahmin = 0
    tahmin_sayisi = 0
    while tahmin != sayi:
        tahmin = int(input("hadi bakalım sayını yaz"))
        tahmin_sayisi += 1
        if tahmin > sayi :
            print(f"{tahmin} sayısı tuttuğum sayıdam büyük tekrar dene.")
        elif tahmin < sayi :
            print(f"{tahmin} sayısı benim tuttuğum sayıdan küçük tekrar dene.")
        else:
            print(f"{tahmin} sayısı tuttuğum sayıya eşit aferin başardın şampiyon.")
elif secim == "somewhat difficult":
     print("demek biraz zor seçtin hadi bakalım 1 ile 40 arası tuttum ")
     sayi  = random.randint(1, 40)
     tahmin = 0
     tahmin_sayisi = 0
     while tahmin != sayi :
         tahmin = int(input("tahminini yaz bakalım evlat ."))
         tahmin_sayisi += 1
         if tahmin > sayi  :
            print(f"{tahmin} sayısı tuttuğum sayıdan büyük hahahaha tekrar dene.")
         elif tahmin < sayi :
             print(f"{tahmin} sayısı tuttuğum sayıdan küçük tekrar dene.")
         else:
            print(f"{tahmin} sayısı benim tuttuğum sayıya eşit aferin başardın evlat .")
elif secim == "difficult":
    print("demek zor seçtin çok zorlanıcaksın evlat 1 ile 50 arası")
    sayi = random.randint(1, 50)
    tahmin = 0
    tahmin_sayisi = 0
    while tahmin != sayi:
        tahmin = int(input("sayını gir bakalım kendini çok bilmiş :"))
        tahmin_sayisi += 1
        if tahmin > sayi :
            print(f"{tahmin} sayısı tuttuğum sayıdan büyük hahaha yapamazsın demiştim .")
        elif tahmin < sayi :
            print(f"{tahmin} sayısı tuttuğum sayıdan küçük sen benim en sevdiğim karaktere benziyosun sen blince söylicem asla pes etmiyorsun")
        else:
            print(f"{tahmin} evet evlat artık bildin ve level atlayıp kendini kanıtladın")
            time.sleep(3)
            print("artık sana açıklama zamanı geldi ")
            time.sleep(2)
            print("senin benzediğin karakter....")
            time.sleep(2)
            print(" senin benzediğin karakter")
            time.sleep(2)
            print("üzgünüm telefon çaldı sonra anlatırım")
elif secim == "incredible" :
    print("demek inanılmazı seçtin sen ne yiğit çıktın 1 ile 60 arası.")
    sayi = random.randint(1, 60)
    tahmin = 0
    tahmin_sayisi = 0
    while tahmin != sayi:
        tahmin = int(input("haddi bakalım bulamicağın sayıyı tut"))
        tahmin_sayisi += 1
        if tahmin > sayi :
            print(f"{tahmin} sayısı tuttuğum sayıdan büyük ya bi bul artık kasma")
        elif tahmin < sayi :
            print(f"{tahmin} sayısı tuttuğum sayıdan küçük bilimisin bende karadeniz şiveside vardur")
        else:
            print(f"hiç beklemezdim ama {tahmin} sayısı tuttuğum sayıya eşit afferun uşağum")
elif secim == "superhuman" :
    print("senin insan olduğunu düşünmüyorum tutuğum sayı 1 ile 100 arası ")
    soru = input("sen insanmısın (evet/hayır) :")
    if soru == "evet":
        print("yemin et zaten hayvanlar ve uzaylılar oyniyamaz zaten ")
    else:
        print("biliyordum yalancı sen insansın neyse devam ")
    sayi = random.randint(1, 100)
    tahmin = 0
    tahmin_sayisi = 0
    while tahmin != sayi:
        tahmin = int(input("hadi bakalım insan olmadığını söyleyen insan tahminin:"))
        tahmin_sayisi += 1
        if tahmin > sayi :
            print(f"{tahmin} sayısı tuttuğum sayıdan büyük belkide sen insan değilsindir çünkü bir insan bunu bilir")
        elif tahmin < sayi :
            print(f"{tahmin} sayısı yanlış tuttuğumdan küçük sen hangi türdensin hayvanlar aleminden")
        else:
            print(f"{tahmin} sayısı kahretsin doğru bildin demekki insansın ama bi üst turu geçemezsin")
elif secim == "you can't do it" :
    print(" bu leveli seçebilecek kadar cesurmusun bakalım bu arada cesur ingilizcede brave demek bu arada söylemeyi unuttum 1 ile 200 arası bilmen lazım istersen pes et ")
    sayi = random.randint(1, 200)
    tahmin = 0
    tahmin_sayisi = 0
    while tahmin != sayi:
        tahmin = int(input("hadi salla kafadan bir şeyler"))
        tahmin_sayisi += 1
        if tahmin > sayi :
            print(f"{tahmin} sayısı tuttuğum sayıdan büyük biliyormusun bu kodu yazmak 1.30 saatimi aldı")
        elif tahmin < sayi :
            print(f"{tahmin} sayısı tuttuğum saydan büyük şu an bitirmek üzereyim saat 12.13")
        else:
            print("doğru :( bittimi dayı")
