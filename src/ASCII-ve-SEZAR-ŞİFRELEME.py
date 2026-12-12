def sezar_sifreleme(metin,kaydirma_anahtar): #GİRİLEN METNİ VE GİRİLEN KARAKTER KAYDIRMA DEĞERİ İLE  ŞİFRELEME
    sifreli_metin = []
    sifre = ""
    for karakter in metin:
        harf=ord(karakter)
        if (harf>64 and harf<91 ):#BÜYÜK HARFLERİN ŞİFRELEME
            if((harf+kaydirma_anahtar)>90):#HARF TAŞMA KONTROLÜ
                sifreli_harf = (harf - 65 + kaydirma_anahtar) % 26 + 65
                atanacak = chr(sifreli_harf)
                sifreli_metin.append(atanacak)
            else:#TAŞMAYAN HARFLERİN ŞİFRELENMESİ
                sifreli_harf = harf+kaydirma_anahtar
                atanacak = chr(sifreli_harf)
                sifreli_metin.append(atanacak)
        elif(harf>96 and harf<123):#KÜÇÜK HARFLERİN ŞİFRELEME
            if((harf+kaydirma_anahtar)>122):#HARF TAŞMA KONTROLÜ
                sifreli_harf = (harf - 97 + kaydirma_anahtar) % 26 + 97
                atanacak = chr(sifreli_harf)
                sifreli_metin.append(atanacak)
            else:#TAŞMAYAN HARFLERİN ŞİFRELENMESİ
                sifreli_harf = harf+kaydirma_anahtar
                atanacak = chr(sifreli_harf)
                sifreli_metin.append(atanacak)
        else:  #SEMBOL VE SAYILARIN DEĞİŞTİRİLMEDEN LİSTEYE KAYIT EDİLMESİ
            atanacak = chr(harf)
            sifreli_metin.append(atanacak)
    for i in range(len(sifreli_metin)):
        sifre += sifreli_metin[i]
    print("Sifreli Metin : " + sifre)

def sezar_cozme(metin,kaydirma_anahtar): #GİRİLEN METNİ VE GİRİLEN KARAKTER KAYDIRMA DEĞERİ İLE ÇÖZME
    sifreli_metin = []
    sifre = ""
    for karakter in metin:
        harf=ord(karakter)
        if (harf>64 and harf<91 ):#BÜYÜK HARF ÇÖZÜMLEME
            if((harf-kaydirma_anahtar)<65):#HARF TAŞMA KONTROLÜ
                sifreli_harf = (harf - 65 - kaydirma_anahtar) % 26 + 65
                atanacak = chr(sifreli_harf)
                sifreli_metin.append(atanacak)
            else:
                sifreli_harf = harf-kaydirma_anahtar
                atanacak = chr(sifreli_harf)
                sifreli_metin.append(atanacak)
        elif(harf>96 and harf<123):#KÜÇÜK HARF ÇÖZÜMLEME
            if((harf-kaydirma_anahtar)<97):#HARF TAŞMA KONTROLÜ
                sifreli_harf = (harf - 97 - kaydirma_anahtar) % 26 + 97
                atanacak = chr(sifreli_harf)
                sifreli_metin.append(atanacak)
            else:#TAŞMYAN HARFLERİN ÇÖZÜMLENMESİ
                sifreli_harf = harf-kaydirma_anahtar
                atanacak = chr(sifreli_harf)
                sifreli_metin.append(atanacak)
        else:  #SEMBOL VE SAYILARIN DEĞİŞTİRİLMEDEN LİSTEYE KAYIT EDİLMESİ
            atanacak = chr(harf)
            sifreli_metin.append(atanacak)
    for i in range(len(sifreli_metin)):
                sifre += sifreli_metin[i]
    print("Orijinal Metin : " + sifre)

def ascii_tablosu_yazdir(metin): #FONKSİYONA VERİLEN METNİN HER KARAKTERİN ÖNCE ASCII KONTROLÜ EĞER SORUN YOKSA ONLUK VE İKİLİK GÖSTERİMİ GÖSTEREN TABLO YAZDIRMA
    for karakter in metin:
        onluk = ord(karakter)
        if onluk > 127:
            print("ASCII dışı karakter tespit edildi. İşlem sonlandırılıyor...")
            return#FONKSİYONU SONLANDIRIR.
    print("-------------------------------------")#ASCII TABLOYU YAZDIRMA BAŞLANGICI
    print("| KARAKTER | ONLUK | İKİLİK(BİNARY) |")
    print("-------------------------------------")
    for karakter in metin:
        onluk = ord(karakter)
        print(f"|{karakter:<10}|{onluk:^7}|{format(onluk,'08b'):^16}|")

    
def menu():#BU FONKSİYON BİZE MENÜLERİ GÖSTERİP GEREKLİ FONKSİYONLARI ÇAĞIRIR 
    while(True):
        print("--------------------------------------------------------")
        print("   ASCII Dönüştürücü ve Sezar Şifreleme/Çözme Konsolu   ")
        print("--------------------------------------------------------")
        print("1- Metnin ASCII Değerlerini Göster")
        print("2- Metni Şifrele(Sezar)")
        print("3- Şifreli Metni Çöz(Sezar)")
        print("0-Cikis")
        try:
            secenek=int(input("Yapmak istediğiniz seçeneği giriniz (0-3): "))
        except ValueError:
            print("Yanlış Tuşladınız Lutfen Tekrar Deneyiniz...")
            continue
        if secenek==1: #ASCII TABLO OLUŞTURMA
            yazi= input("Bir metin giriniz: ")
            while(not yazi):
                print("Metin girmediniz. Tekrar deneyiniz...\n")
                yazi= input("Bir metin giriniz: ")
            ascii_tablosu_yazdir(metin=yazi)
        elif secenek==2: #METİN ŞİFRELEME (SEZAR)
            yazi = input("Bir metin giriniz: ")
            try:
                kaydirma= int(input("Kaydırma miktarı: "))
            except ValueError:
                print("Lütfen tam sayı giriniz. Baştan Tekrar Deneyiniz. ")
                continue
            kaydirma=kaydirma % 26
            sezar_sifreleme(metin=yazi,kaydirma_anahtar=kaydirma)
        elif secenek==3: #METİN ÇÖZME (SEZAR)
            yazi = input("Bir metin giriniz: ")
            try:
                kaydirma= int(input("Kaydırma miktari: "))
            except ValueError:
                print("Lütfen tam sayı giriniz. Baştan Tekrar Deneyiniz. ")
                continue
            kaydirma=kaydirma % 26            
            sezar_cozme(metin=yazi,kaydirma_anahtar=kaydirma)
        elif secenek==0: #ÇIKIŞ
            print("ÇIKIŞ YAPILIYOR...")
            break
        else:
            print("Yanlış Tuşladınız Lütfen Tekrar Deneyiniz...")


menu()
