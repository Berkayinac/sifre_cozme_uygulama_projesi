import ortak_fonksiyonlar as ortak
import pandas as pd

from sabitler import ALFABE
from pathlib import Path

import itertools
import math

class substitution():
    
    SORGULANAN_KELIME_PATTERNLERI_VE_KELIMELERI = {}
    GRUPLANDIRILMIS_TUM_VERILER = {}
    SIK_KELIMELER = set()
    
    def __init__(self):
        self.ortak_nesne = ortak.ortak_fonksiyonlar()
    
    def temel_substitution(self, metin, anahtar_alfabe, islem):
        metin, ekstra_karakterler = self.ortak_nesne.metni_normalize_et(metin)
        anahtar_alfabe, _ = self.ortak_nesne.metni_normalize_et(anahtar_alfabe)
        
        son_metin = ""
        
        if islem == "+":
            for harf in metin:
                son_metin += anahtar_alfabe[ALFABE.index(harf)]
        else:
            for harf in metin:
                son_metin += ALFABE[anahtar_alfabe.index(harf)]
        
        return son_metin, ekstra_karakterler
    
    def sifrele(self, metin, anahtar_alfabe):
        return self.temel_substitution(metin, anahtar_alfabe, "+")
    
    def desifrele(self, sifrelenmis_metin, anahtar_alfabe):
        return self.temel_substitution(sifrelenmis_metin, anahtar_alfabe, "-")
    
    def kelime_kalibini_tespit_et(self, kelime):
        # abaküs kelimesi -> 0.1.0.2.3.4    
        harf_sayi_ikilisi = {}
        kelime_kalibi = ""
        sayac = 0
        for harf in kelime:
            if harf not in harf_sayi_ikilisi:
                harf_sayi_ikilisi[harf] = harf_sayi_ikilisi.get(harf, sayac)
                sayac += 1
        
        for harf in kelime:
            kelime_kalibi += str(harf_sayi_ikilisi[harf]) + "."
        
        kelime_kalibi = kelime_kalibi.rstrip(".")
        
        return kelime_kalibi
    
    def csv_oku(self):
        dosya_yolu = Path(__file__).parent.parent / "veriler" / "kelime_kaliplari_genisletilmis.csv"
        tum_veriler = pd.read_csv(dosya_yolu, encoding="utf-8", keep_default_na=False)
        
        id_listesi = tum_veriler["id"].tolist()
        kelime_listesi = tum_veriler["kelime"].tolist()
        kelime_kalip_listesi = tum_veriler["kelime_kalibi"].tolist()
        
        for kelime_id, kelime, kelime_kalip in zip(id_listesi, kelime_listesi, kelime_kalip_listesi):
            if kelime_id <= 5000:
                self.SIK_KELIMELER.add(kelime)
                
            if kelime_kalip in self.GRUPLANDIRILMIS_TUM_VERILER:
                self.GRUPLANDIRILMIS_TUM_VERILER[kelime_kalip].append([kelime_id, kelime])
            else:
                self.GRUPLANDIRILMIS_TUM_VERILER[kelime_kalip] = [[kelime_id, kelime]]

    def csv_sozlukteki_kelime_kaliplarina_gore_kelimeleri_bul(self, kelime_kalibi, id_siniri=20000):
        kelime_listesi = []
        
        if self.GRUPLANDIRILMIS_TUM_VERILER == {}:
            self.csv_oku()
        
        if kelime_kalibi not in self.GRUPLANDIRILMIS_TUM_VERILER:
            return kelime_listesi
        
        for kelime_id, kelime in self.GRUPLANDIRILMIS_TUM_VERILER[kelime_kalibi]:
            if kelime_id <= id_siniri:
                kelime_listesi.append(kelime)
        
        return kelime_listesi
    
    def sifreli_kelimelere_karsilik_gelen_potansiyel_kelime_gruplarini_bul(self, sifrelenmis_metin, id_siniri=20000):
        metindeki_kelime_listesi = self.ortak_nesne.metindeki_kelimeleri_listele(sifrelenmis_metin)
        kelime_sozlugu = { "JOKER_KELIME": [] }
        eklenen_kelimeler = []
        
        for kelime_index in range(len(metindeki_kelime_listesi)):
            
            kelime = metindeki_kelime_listesi[kelime_index]

            kontrol = True
            for harf in kelime:
                if harf not in ALFABE:
                    kontrol = False
                    break
                
            if kontrol == False:
                continue
            if kelime in eklenen_kelimeler:
                continue
            
            eklenen_kelimeler.append(kelime)
            kelime_kalibi = self.kelime_kalibini_tespit_et(kelime)
            potansiyel_kelime_listesi = self.csv_sozlukteki_kelime_kaliplarina_gore_kelimeleri_bul(kelime_kalibi, id_siniri)
            
            if kelime in kelime_sozlugu:
                kelime_sozlugu[kelime].extend(potansiyel_kelime_listesi)
            else:
                kelime_sozlugu[kelime] = potansiyel_kelime_listesi.copy()
                
        kelime_sozlugu.pop("JOKER_KELIME", None)
        
        sirali_kelime_sozlugu = dict(sorted(kelime_sozlugu.items(), key=lambda x: len(x[1])))
        
        return sirali_kelime_sozlugu
    
    def budama(self, sifrelenmis_metin, id_siniri=20000):
        sirali_potansiyel_kelime_sozlugu = self.sifreli_kelimelere_karsilik_gelen_potansiyel_kelime_gruplarini_bul(sifrelenmis_metin, id_siniri)
        
        tek_sozluk = self.ortak_nesne.bos_harf_listesi_ver()
        alfabe_yasakli_harfler = set() # potansiyel harfler içerisinde alfabedeki harf, şifredeki harf ile eşleştiyse eşleşen alfabedeki harfleri tutar.
        sifreli_yasakli_harfler = set() # potansiyel harfler içerisinde şifreli harf, alfabedeki harf ile eşleştiyse eşleşen şifreli harfleri tutar.
        
        cozulmesi_gereken_diger_sozluk_harfleri = self.ortak_nesne.bos_harf_listesi_ver() # tüm geriye kalan harfler
          
        for kelime, aday_potansiyel_kelime_listesi in sirali_potansiyel_kelime_sozlugu.items():
            
            potansiyel_kelime, belli_olan_indexler = self.potansiyel_kelimeyi_olusturmaya_basla(kelime, alfabe_yasakli_harfler, tek_sozluk)
            
            # --> BELİRLENMİŞ İNDEXLER VARSA BURADAKİ İNDEX'LERİN ASIL HARF'İNİN NE OLDUĞU BİLİNDİĞİ İÇİN
            # --> HARF_INDEX'LERİ KULLANILARAK BELİRLENMİŞ HARFLERİN OLDUĞU KELİMELER SADECE POTANSİYEL KELİME OLARAK KABUL EDİLECEK.
            # --> potansiyel kelimenin belli olan (0,4,8.indexi == K,L,M olan kelimeleri çekecez)
            
            if belli_olan_indexler is not None:  
                if len(belli_olan_indexler) > 0:
                    self.belirlenen_indexlere_gore_tutan_harflere_sahip_kelimeleri_getir(sirali_potansiyel_kelime_sozlugu, kelime, aday_potansiyel_kelime_listesi, potansiyel_kelime, belli_olan_indexler)

            # BURADA POTANSİYEL KELİMELERE AYRI AYRI TEKRARDAN BAKILMASI GEREKİYOR BİR ÖNCEKİ ŞİFRELİ KELİMEYE AİT aday_potansiyel_sozluğün karşılık bulduğu kelimelerin gelmesi gerekiyor.
            # DAHA SONRA TUTAN KELİMELER GELDİĞİNDE bunlarla yeni sozluk işlemi yapılması gerekiliyor.
            

            # (belirlenen_indexlere_gore_tutan_harflere_sahip_kelimeleri_getir) YUKARIDAKİ FONKSİYON -> NET BELİRLENMİŞ OLAN HARFLERİ YAZARAK KISITLIYOR BU FONKSİYON İSE OLABİLİRLİ OLANLARLA KISITLAMAYA DEVAM EDİYOR.
            # PIVIDIKUK'un hangi indexindeki hangi harf olabilirse onların sadece gelmesini sağlamak
            # BURADA ŞUNA BAKILMALI -->  PIVIDIKUK -> KELİMESİ HANGİ KELİMELER OLABİLİR BU KELİMELERİN TESPİT EDİLMESİ GEREKİYOR.
            # ÖRNEK OLARAK -> PIVIDIKUK -> şifreli 'D' harfi -> K,M,N,G,C,Z,L,R olabilirmiş yani 4.index'deki D harfi bize diğer olası kelimelerde de bu harfler 4.indexde olmalı dememiz gerekiyor.
            # PIVIDIKUK -> BARAKANIN, DAYAMANIN, DELEGENİN, DERECENİN
                    #D 4.index
            bulunmasi_gereken_indexi = 1000 # D harfi
            bulunacak_harfler = None # 10-20 tane denenecek harf
            silinecek_kelimeler = set()
            for sifreli_harf_index in range(len(kelime)):
                if len(cozulmesi_gereken_diger_sozluk_harfleri[kelime[sifreli_harf_index]]) > 0:
                    bulunmasi_gereken_indexi = sifreli_harf_index
                    bulunacak_harfler = cozulmesi_gereken_diger_sozluk_harfleri[kelime[sifreli_harf_index]].copy()
                
                    for kontrol_potansiyel_kelime in sirali_potansiyel_kelime_sozlugu[kelime]: # BARAKANIN, DAYAMANIN, DELEGENİN, DERECENİN
                        kontrol_edilecek_harf = kontrol_potansiyel_kelime[bulunmasi_gereken_indexi]
                        
                        if kontrol_edilecek_harf not in bulunacak_harfler:
                            silinecek_kelimeler.add(kontrol_potansiyel_kelime)

            for silinecek_kelime in silinecek_kelimeler:
                sirali_potansiyel_kelime_sozlugu[kelime].remove(silinecek_kelime)

            aday_potansiyel_sozluk = self.aday_potansiyel_sozluk_olustur(kelime, sirali_potansiyel_kelime_sozlugu[kelime])

            # --> POTANSİYEL EŞLEŞMELERDE EĞER 1-1 EŞLEŞMİŞ HARFLER VARSA DAHA ÖNCEDEN TEK SOZLUĞE EKLENDİYSE OLASI TÜM POTANSİYEL EŞLEŞMELER İPTAL EDİLDİ.
            # --> HARF DEDİĞİM YER -> ASLINDA ŞİFRELİ OLAN HARFLER BU ŞİFRELİ HARFİ GÖRÜNCE KARŞISINDAKİ LİSTEDEKİ 1 ELEMAN İSE NET OLARAK ALFABEDEKİ KARŞILIĞI OLAN ELEMAN
            # --> ÖRNEK OLARAK -> ÜCKJCĞCVNKZCK -> Z şifreli harfi -> Alfabe'de -> [D] harfine eşit 
            for harf, liste in aday_potansiyel_sozluk.items():
                
                if len(sifreli_yasakli_harfler) > 0:
                    if harf in sifreli_yasakli_harfler: # ŞİFRELİ Z'nin tutulduğu liste
                        aday_potansiyel_sozluk[harf].clear()
                        
                    self.karsiligi_olan_harfleri_potansiyel_harflerden_cikart(alfabe_yasakli_harfler, liste)

                self.sozlugu_ve_yasakli_harfleri_guncelle(tek_sozluk, alfabe_yasakli_harfler, sifreli_yasakli_harfler, harf, liste)
                
                for eleman in liste:
                    if eleman not in cozulmesi_gereken_diger_sozluk_harfleri[harf]:
                        cozulmesi_gereken_diger_sozluk_harfleri[harf].append(eleman)
    
        return tek_sozluk 

    def karsiligi_olan_harfleri_potansiyel_harflerden_cikart(self, alfabe_yasakli_harfler, 
                                                             aday_potansiyel_sozluk_kelimeye_ait_liste):
        cikarilacak_harfler = []
        
        for aday_harf in aday_potansiyel_sozluk_kelimeye_ait_liste:
            if aday_harf in alfabe_yasakli_harfler:
                cikarilacak_harfler.append(aday_harf)
        
        for harf in cikarilacak_harfler:
            aday_potansiyel_sozluk_kelimeye_ait_liste.remove(harf)

    def sozlugu_ve_yasakli_harfleri_guncelle(self, tek_sozluk, alfabe_yasakli_harfler, sifreli_yasakli_harfler, harf, aday_potansiyel_sozluk_kelimeye_ait_liste):
            # --> EŞLEŞME YAPILMADIYSA VE BULUNDUYSA 1-1 EŞLEŞEN BİR HARF DİREKT OLARAK TEK SOZLUĞE EKLENSİN. 
            # --> VE YASAKLI HARF'LERE DE EKLENSİN Kİ YUKARIDAKİ İF GÖREVİNİ YAPABİLSİN. AYNI ZAMANDA 2 TANE HARF'TE OTOMATİK ELENMİŞ OLSUN
            #                ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ
           #ORNEK_ANAHTAR = "IDJRBCOÇİÖUNFPMŞKLSÜĞVAYGHTEZ"
        if len(aday_potansiyel_sozluk_kelimeye_ait_liste) == 1:
            if aday_potansiyel_sozluk_kelimeye_ait_liste[0] not in alfabe_yasakli_harfler: # ŞİFRELİ HARFİN KARŞILIĞI OLAN -> [D] listesinin tutulduğu liste 
                tek_sozluk[harf].append(aday_potansiyel_sozluk_kelimeye_ait_liste[0])
                alfabe_yasakli_harfler.add(aday_potansiyel_sozluk_kelimeye_ait_liste[0])
                sifreli_yasakli_harfler.add(harf)

    def belirlenen_indexlere_gore_tutan_harflere_sahip_kelimeleri_getir(self, sirali_potansiyel_kelime_sozlugu, kelime, aday_potansiyel_kelime_listesi, potansiyel_kelime, belli_olan_indexler):
        yeni_aday_potansiyel_kelime_listesi = []
        for aday_potansiyel_kelime in aday_potansiyel_kelime_listesi:
                        # her bir potansiyel kelime geliyor belirlenmiş index'lerdeki harfler bire bir aynıysa
                        # o zaman ben bunu yeni listeme ekliyorum ve bu liste içerisinde harflerimi arıyorum.
            suana_kadar_ayni = True
            for harf_index in belli_olan_indexler:
                if potansiyel_kelime[harf_index] == aday_potansiyel_kelime[harf_index]:
                    continue
                else:
                    suana_kadar_ayni = False
                    break
                        
            if suana_kadar_ayni:    
                yeni_aday_potansiyel_kelime_listesi.append(aday_potansiyel_kelime)
                    
        sirali_potansiyel_kelime_sozlugu[kelime] = yeni_aday_potansiyel_kelime_listesi   

    # --> EĞERKİ DAHA ÖNCEDEN 1-1 EŞLEŞMİŞ OLAN HARFLER VARSA VE BU HARFLER O ANKİ KELİMEDE GEÇİYORSA;
    # --> BU HARFLERİ YENİ POTANSİYEL_KELİME ÜZERİNDE BİRLEŞTİREREK SADECE O HARFLERİN OLDUĞU KELİMEYİ VE İNDEX LİSTESİNİ DÖNDÜRÜYORUM
    def potansiyel_kelimeyi_olusturmaya_basla(self, sifreli_kelime, alfabe_yasakli_harfler, tek_sozluk):
        
        potansiyel_kelime = sifreli_kelime # PIVIDIKUK
        belli_olan_indexler = None

        if len(alfabe_yasakli_harfler) > 0:
            potansiyel_kelime = list(potansiyel_kelime) # P,I,V,I,D,I,K,U,K
            belli_olan_indexler = []
            
            for harf_index in range(len(sifreli_kelime)):
                if len(tek_sozluk[sifreli_kelime[harf_index]]) > 0:
                    #şifreli harfte Z gördüğüm yere -> [D] yazacam
                    #     P         ,I,V,I,D,I,K,U,K             P - k
                    potansiyel_kelime[harf_index] = tek_sozluk[sifreli_kelime[harf_index]][0]
                    belli_olan_indexler.append(harf_index)
                
        return potansiyel_kelime, belli_olan_indexler
    
    def aday_potansiyel_sozluk_olustur(self, sifrelenmis_kelime, aday_kelime_listesi):
        
        aday_potansiyel_sozluk = self.ortak_nesne.bos_harf_listesi_ver()
        
        for aday_kelime in aday_kelime_listesi:
            for harf_index in range(len(sifrelenmis_kelime)):
                if aday_kelime[harf_index] not in aday_potansiyel_sozluk[sifrelenmis_kelime[harf_index]]:
                    aday_potansiyel_sozluk[sifrelenmis_kelime[harf_index]].append(aday_kelime[harf_index])

        return aday_potansiyel_sozluk

    def coz(self, gonderilen_sifrelenmis_metin):
        id_siniri = 437932
        sonuc_tum_veri = self.budama(gonderilen_sifrelenmis_metin, id_siniri)

        yeni_anahtar = ""
        anahtari_tersine_cevir = {}

        for sifreli_harf, alfabedeki_karsiligi in sonuc_tum_veri.items():
            if alfabedeki_karsiligi:
                anahtari_tersine_cevir[alfabedeki_karsiligi[0]] = sifreli_harf

        alfabe_tarafinda_karsiligi_olmayan_harfler = []
        sifreli_harf_tarafinda_karsiligi_olmayan_harfler = list(ALFABE)
        for harf in ALFABE:
            if harf not in anahtari_tersine_cevir: # alfabe tarafında var mı,  yoksa ekle. 
                alfabe_tarafinda_karsiligi_olmayan_harfler.append(harf)
            else:
                sifreli_harf_tarafinda_karsiligi_olmayan_harfler.remove(anahtari_tersine_cevir[harf])
        
        gonderilen_sifrelenmis_metin_normalize, _ = self.ortak_nesne.metni_normalize_et(gonderilen_sifrelenmis_metin)
        sifreli_harf_metinde_var = []
        sifreli_harf_metinde_yok = []
        for harf in sifreli_harf_tarafinda_karsiligi_olmayan_harfler:
            if harf in gonderilen_sifrelenmis_metin_normalize:
                sifreli_harf_metinde_var.append(harf)
            else:
                sifreli_harf_metinde_yok.append(harf)
                
        if sifreli_harf_metinde_var == [] or (len(sifreli_harf_metinde_var) == 1 
                                              and len(alfabe_tarafinda_karsiligi_olmayan_harfler) == 1):
            for harf in ALFABE:
                if harf in alfabe_tarafinda_karsiligi_olmayan_harfler:
                    anahtari_tersine_cevir[harf] = sifreli_harf_tarafinda_karsiligi_olmayan_harfler.pop()
        
        else:
            denenecek_anahtar_listesi = []
            
            sifreli_eleman_sayisi = len(sifreli_harf_metinde_var)
            alfabe_eleman_sayisi = len(alfabe_tarafinda_karsiligi_olmayan_harfler)
            
            if math.perm(alfabe_eleman_sayisi, sifreli_eleman_sayisi) > 10000:
                return "Yeterli harf eşleştirilmesi sağlanamadı", " "

            for yerler in itertools.permutations(alfabe_tarafinda_karsiligi_olmayan_harfler, sifreli_eleman_sayisi):
                denenecek_anahtar = anahtari_tersine_cevir.copy()
                
                for alfabe_harf, sifreli_harf in zip(yerler, sifreli_harf_metinde_var):
                    denenecek_anahtar[alfabe_harf] = sifreli_harf
                    
                sifreli_harf_metinde_yok_kopya = sifreli_harf_metinde_yok.copy()
                for harf in alfabe_tarafinda_karsiligi_olmayan_harfler:
                    if harf not in denenecek_anahtar:
                        denenecek_anahtar[harf] = sifreli_harf_metinde_yok_kopya.pop()

                denenecek_anahtar_listesi.append(denenecek_anahtar)
                 
            if len(denenecek_anahtar_listesi) > 0:
                metin_ve_anahtar = []
                ekstra_karakterler = None
                for denenecek_anahtar in denenecek_anahtar_listesi:
                    yeni_anahtar = ""
                    
                    sorted_tersine_cevir = dict(sorted(denenecek_anahtar.items(), key=lambda x: ALFABE.index(x[0])))
                    
                    for _, sifreli_harf in sorted_tersine_cevir.items():            
                        yeni_anahtar += sifreli_harf

                    desifrelenmis_metin, ekstra_karakterler = self.desifrele(gonderilen_sifrelenmis_metin, yeni_anahtar)
                    metin_ve_anahtar.append((desifrelenmis_metin, yeni_anahtar))
                
                return self.substitution_turkce_metni_bul(metin_ve_anahtar, ekstra_karakterler)
       
        
        sorted_tersine_cevir = dict(sorted(anahtari_tersine_cevir.items(), key=lambda x: ALFABE.index(x[0])))
        
        for _, sifreli_harf in sorted_tersine_cevir.items():            
            yeni_anahtar += sifreli_harf
            
        desifrelenmis_metin, ekstra_karakterler = self.desifrele(gonderilen_sifrelenmis_metin, yeni_anahtar)
        desifrelenmis_metin = self.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(desifrelenmis_metin, ekstra_karakterler)
        
        return (desifrelenmis_metin, yeni_anahtar)
    
    def substitution_turkce_metni_bul(self, ziplenmis_metinler, ekstra_karakterler):
        en_iyi_metin = ""
        en_iyi_anahtar = ""
        en_iyi_turkce_kelime_sayisi = 0
        en_iyi_tercih_edilen_kelimeler_sayisi = 0 # daha sık kullanılan kelimelerin sayısı
            
        sozluk_kelime_listesi = self.ortak_nesne.kelime_sozlugunden_veri_getir()
        
        for metin, denenecek_anahtar in ziplenmis_metinler:
            metin = self.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(metin, ekstra_karakterler)
            kelimeler = self.ortak_nesne.metindeki_kelimeleri_listele(metin)
            turkce_kelime_sayaci = 0
            tercih_edilen_kelime_sayaci = 0
            
            for kelime in kelimeler:
                if kelime in self.SIK_KELIMELER:
                    turkce_kelime_sayaci += 1
                    tercih_edilen_kelime_sayaci += 1
                    
                elif kelime in sozluk_kelime_listesi:
                    turkce_kelime_sayaci += 1
            
            if en_iyi_turkce_kelime_sayisi < turkce_kelime_sayaci or (en_iyi_turkce_kelime_sayisi == turkce_kelime_sayaci and en_iyi_tercih_edilen_kelimeler_sayisi < tercih_edilen_kelime_sayaci):
                en_iyi_metin = metin
                en_iyi_anahtar = denenecek_anahtar
                en_iyi_turkce_kelime_sayisi = turkce_kelime_sayaci
                en_iyi_tercih_edilen_kelimeler_sayisi = tercih_edilen_kelime_sayaci
            
        if en_iyi_turkce_kelime_sayisi == 0:
            return "Uygun metin bulunmadı", "Uygun anahtar kelime bulunamadı"
        
        return en_iyi_metin, en_iyi_anahtar



if __name__ == "__main__": 
   
    ORNEK_ANAHTAR = "YFLŞBHOÜDJRZGMTCIÖVEKSAĞNUÇİP"

    substitution_nesne = substitution()

    # kelime_kaliplari_listesi = substitution_nesne.sozlukteki_kelime_kaliplarina_gore_kelimeleri_bul(kalip)
    harfler_listesi = substitution_nesne.ortak_nesne.bos_harf_listesi_ver()
    
    #yeni_metin = ("Bir zamanlar küçük bir kasabanın kenarında yaşayan genç bir adam vardı.") # metin ne kadar kısa olursa toplanan bilgi o kadar az olduğu için çözüm zorlaşıyor.

    yeni_metin = ("Bir zamanlar küçük bir kasabanın kenarında yaşayan genç bir adam vardı. Her sabah erkenden uyanır, penceresinden görünen dağları izler ve hayatının bir gün değişeceğine inanırdı. Kasabada herkes birbirini tanır, günler birbirine benzeyen bir düzen içinde geçerdi. Ancak genç adamın içinde, kimsenin bilmediği büyük bir merak ve keşfetme arzusu vardı. Bir gün evinin tavan arasında eski bir sandık buldu. Sandığın içinde sararmış haritalar, birkaç mektup ve üzerinde garip semboller bulunan küçük bir defter duruyordu. Defteri açtığında ilk sayfada yalnızca şu cümle yazıyordu: Aradığın şey, cesaret edemediğin yolun sonunda seni bekliyor. Bu sözler onun zihninden çıkmıyor,geceleri uyumasına bile engel oluyordu. Birkaç gün boyunca defterin içindeki sembolleri inceleyerek ne anlama geldiklerini çözmeye çalıştı. Sonunda haritalardan birinin kasabanın kuzeyindeki terk edilmiş ormanı gösterdiğini fark etti. Ertesi sabah çantasına biraz yiyecek, su ve defteri koyarak yola çıktı. Ormana girdiğinde ağaçlar o kadar sıkydı ki güneş ışığı bile yere ulaşmakta zorlanıyordu. Bir süre ilerledikten sonra haritada işaretlenmiş eski bir taş köprüye ulaştı. Köprününaltından akan suyun sesi, ormanın sessizliğini bozuyordu. Köprünün diğer tarafında küçük bir patika bulunuyordu ve patikanın sonunda kayaların arasına gizlenmiş bir kapı vardı. Kapının üzerinde defterde gördüğü sembollerin aynısı işlenmişti. Kapıyı iterek açtığında karşısında karanlık bir tünel belirdi. İçeri girmekten korkmasına rağmen merakına yenik düşerek adım attı.Tünelin duvarlarında eski insanların yaşadığına dair çizimler ve yazılar vardı. Derinlere ilerledikçe hava soğuyor ve sessizlik daha da ağırlaşıyordu. Bir noktada tünel genişleyerek büyük bir yeraltı odasına açıldı. Odanın ortasında taş bir masa ve masanın üzerinde parlayan küçük bir küre bulunuyordu. Küreye dokunduğu anda odanın duvarları ışıkla doldu ve geçmişten görüntüler belirmeye başladı. Görüntülerde kasabanın çok eski zamanlarda büyük bir şehir olduğu ve insanların gelişmiş bir uygarlık kurduğu görülüyordu. Ancak bilinmeyen bir felaket nedeniyle şehir terk edilmiş ve insanlar farklı yerlere dağılmıştı. Genç adam, bulduğu defterin bu uygarlığın son bilgilerini taşıdığını anladı. Küre aniden karardı ve odanın içinde derin bir ses yankılandı. Ses, uygarlığın yeniden doğabilmesi için bilgilerin dünyaya ulaştırılması gerektiğini söylüyordu. Genç adam küreyi alarak tünelden geri döndü ve gün batımına doğru kasabaya ulaştı. Ertesi gün yaşlı öğretmenine bulduklarını anlattı ve defteri gösterdi. Öğretmeni sembolleri görünce şaşkınlıkla ayağa kalktı çünkü bu işaretleri yıllardır araştırıyordu. Birlikte defterdeki bilgileri çözmeye başladılar ve kısa sürede kasabanın geçmişi hakkında birçok gerçeği ortaya çıkardılar. Haber yayıldıkça kasabaya farklı şehirlerden araştırmacılar gelmeye başladı. Genç adam artık sıradan hayatına dönmeyeceğini biliyordu. Ancak keşfettiği şeyin yalnızca geçmişe ait olmadığını, geleceği de değiştirebileceğini düşünüyordu. Yıllar sonra kasaba büyük bir araştırma merkezine dönüştü ve dünyanın dört bir yanından insanlar buraya gelmeye başladı. Genç adam ise bütün bu gelişmelerin ortasında hala ilk günkü merakını koruyordu. Çünkü onun için en büyük ödül, bulduğu hazineler değil, bilinmeyene doğru atılan ilk adımın heyecanıydı.")

    #yeni_metin = "Bir zamanlar küçük bir köyde yaşlı bir adam yaşardı. Her sabah erkenden kalkar, bahçesindeki ağaçları sular ve kuşlara yem verirdi. Köyün çocukları onu çok severdi çünkü akşamları onlara eski zamanlardan kalma hikayeler anlatırdı. Bir gün şehirden genç bir öğretmen geldi ve okulda çocuklara okumayı öğretmeye başladı. Yaşlı adam bu duruma çok sevindi, kendi kitaplarını okula bağışladı ve çocukların kütüphanede vakit geçirmesini istedi. Yıllar geçtikçe köydeki herkes okumayı öğrendi ve adamın hikayeleri kitaplarda yaşamaya devam etti."

    #yeni_metin = "Kuzey denizinde hava koşulları kötüleşmeye başladı. Düşman gemilerinin son iki gündür doğuya doğru ilerlediği gözlemlendi. Keşif uçakları sabah saatlerinde bölgede üç ticaret gemisi tespit etti. Gemilerin kuzey rotasını takip ettiği düşünülüyor. Denizaltı birlikleri mevcut konumlarını korumalıdır. Yeni emir gelene kadar telsiz haberleşmesi minimum seviyede tutulacaktır. Yakıt durumu kontrol edilmeli ve gerekli ikmal hazırlıkları tamamlanmalıdır. Düşman filosunun hareketleri sürekli olarak takip edilmelidir. Gece operasyonları için hava koşullarının uygun olması beklenmektedir. Komutanlık yeni bilgileri en kısa sürede iletecektir."

    #yeni_metin = "Kuzey Atlantik bölgesinde hava koşulları son üç gündür önemli ölçüde değişmiştir. Şiddetli rüzgar ve yoğun sis nedeniyle keşif uçaklarının görüş mesafesi oldukça azalmıştır. Komutanlık, bölgedeki tüm deniz birliklerinin mevcut konumlarını korumasını ve yeni emirleri beklemesini istemektedir. Sabah saatlerinde gönderilen keşif raporlarına göre düşman filosuna ait birkaç ticaret gemisi kuzeydoğu yönünde ilerlemektedir. Gemilerin taşıdığı yük hakkında henüz kesin bir bilgi elde edilememiştir. Ancak önceki raporlar, bu gemilerin önemli miktarda yakıt ve askeri malzeme taşıdığını göstermektedir. Bu nedenle bölgedeki denizaltı birliklerinin dikkatli hareket etmesi gerekmektedir. İkinci denizaltı filosu mevcut görevini sürdürmeli ve gereksiz telsiz haberleşmesinden kaçınmalıdır. Herhangi bir düşman gemisi tespit edildiğinde bilgiler doğrudan merkez komutanlığına iletilmelidir. Mesajların gönderilmesi sırasında belirlenen haberleşme kurallarına kesinlikle uyulmalıdır. Özellikle gece saatlerinde yapılan iletişimlerde güvenlik önlemleri artırılmalıdır. Hava durumu raporlarına göre önümüzdeki kırk sekiz saat içerisinde bölgede yoğun yağış beklenmektedir. Bu durum deniz operasyonlarını zorlaştırabilir. Bununla birlikte kötü hava koşulları düşman gemilerinin hareketlerini de sınırlayacaktır. Komutanlık, mevcut durumun dikkatli şekilde değerlendirilmesini ve gereksiz risk alınmamasını emretmektedir. Batı bölgesindeki askeri birliklerden alınan son bilgilere göre düşman hava kuvvetleri faaliyetlerini artırmıştır. Keşif uçaklarının belirli aralıklarla bölge üzerinde uçuş yaptığı bildirilmiştir. Kıyı savunma birlikleri olası saldırılara karşı hazırlıklı olmalıdır. Tüm askeri tesislerin güvenliği kontrol edilmeli ve gerekli önlemler alınmalıdır. Merkez komutanlığı, yeni operasyon planının hazırlanması için bütün birliklerden güncel durum raporu istemektedir. Yakıt miktarı, mühimmat durumu, personel sayısı ve teknik ekipmanların çalışma durumu ayrı ayrı bildirilmelidir. Eksik malzemelerin listesi hazırlanarak ikmal merkezine gönderilmelidir. Acil ihtiyaçlar diğer taleplerden ayrı olarak belirtilmelidir. Önümüzdeki günlerde yapılacak operasyonların başarısı, birlikler arasındaki koordinasyona bağlıdır. Bu nedenle her komutan kendi sorumluluk alanındaki gelişmeleri yakından takip etmelidir. Emirler değiştirilmediği sürece mevcut görev planı uygulanmaya devam edecektir. Yeni bir talimat alınması durumunda bütün birlikler derhal bilgilendirilecektir. Son olarak tüm personelin haberleşme güvenliği konusunda dikkatli olması hatırlatılmaktadır. Şifreli mesajlar yalnızca yetkili personel tarafından çözümlenmelidir. Şüpheli yayınlar ve olağan dışı telsiz faaliyetleri derhal rapor edilmelidir. Komutanlık yeni emirleri beklemekte ve bütün birliklerin görevlerini eksiksiz yerine getirmesini istemektedir."

    #yeni_metin = "Bilim insanları yeni bir yıldız keşfettiklerini açıkladı. Gözlemler, yıldızın güneşten yaklaşık iki kat daha büyük olduğunu gösteriyor. Araştırmacılar önümüzdeki aylarda bu yıldızın çevresinde gezegen olup olmadığını incelemek için teleskop verilerini dikkatle analiz edecekler."

    #sifrelenmis_metin, ekstra_karakterler = substitution_nesne.sifrele("Bir zamanlar küçük bir kasabanın kenarında yaşayan genç bir adam vardı. Her sabah erkenden uyanır, penceresinden görünen dağları izler", ORNEK_ANAHTAR)
    sifrelenmis_metin, ekstra_karakterler = substitution_nesne.sifrele(yeni_metin, ORNEK_ANAHTAR)
    gonderilen_sifrelenmis_metin = substitution_nesne.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(sifrelenmis_metin, ekstra_karakterler)

    print(substitution_nesne.coz(gonderilen_sifrelenmis_metin))