import pandas as pd
import string

from sabitler import ALFABE, TURKCE_FREKANS, TOPLAM_GECEN_HARF_SAYILARI
from pathlib import Path

class ortak_fonksiyonlar():
    
    KELIME_SOZLUGU = None
    
    def __init__(self):
        pass
    
    def metni_normalize_et(self, metin):
        buyuk_harf_cevirilmis_metin = metin.replace("i", "İ").replace("ı", "I").upper()
        normalize_edilmis_metin = ""
        ekstra_karakterler = []
        metin_liste = []
        alfabe_set = set(ALFABE)
       
        for harf_index in range(len(buyuk_harf_cevirilmis_metin)):
            if buyuk_harf_cevirilmis_metin[harf_index] in alfabe_set:
                metin_liste.append(buyuk_harf_cevirilmis_metin[harf_index])
            else:
                ekstra_karakterler.append((buyuk_harf_cevirilmis_metin[harf_index], harf_index))
        
        normalize_edilmis_metin = "".join(metin_liste)
        return normalize_edilmis_metin, ekstra_karakterler
    
    def metindeki_eksik_karakterleri_yeniden_koy(self, metin, ekstra_karakterler):
        metin_listesi = list(metin)
        for karakter, index in ekstra_karakterler:
            metin_listesi.insert(index, karakter)
        
        return "".join(metin_listesi)
    
    def metni_sutunlara_ayir(self, metin, anahtar_uzunluk):
        sutunlar = []
        for baslangic in range(anahtar_uzunluk):
            sutunlar.append(metin[baslangic::anahtar_uzunluk])
        return sutunlar  
    
    def bos_harf_listesi_ver(self):
        harf_listesi = {    "A": [], "B": [], "C": [], "Ç": [], "D": [],
                            "E": [], "F": [], "G": [], "Ğ": [], "H": [],
                            "I": [], "İ": [], "J": [], "K": [], "L": [],
                            "M": [], "N": [], "O": [], "Ö": [], "P": [],
                            "R": [], "S": [], "Ş": [], "T": [], "U": [],
                            "Ü": [], "V": [], "Y": [], "Z": []
                            }
        
        return harf_listesi
    
    def metindeki_kelimeleri_listele(self, sifrelenmis_metin):
        sifrelenmis_metin = sifrelenmis_metin.replace("i", "İ").replace("ı", "I").upper()
        sifrelenmis_metin = sifrelenmis_metin.strip()
        sifrelenmis_metin = sifrelenmis_metin.translate(str.maketrans("", "", string.punctuation))
        sifrelenmis_metin = " " + sifrelenmis_metin
        return sifrelenmis_metin.split()

    def kelime_sozlugunden_veri_getir(self):
        if self.KELIME_SOZLUGU != None:
            return self.KELIME_SOZLUGU
        
        dosya_yolu = Path(__file__).parent.parent / "veriler" / "kelime_kaliplari_genisletilmis.csv"
        tum_veriler = pd.read_csv(dosya_yolu, encoding="utf-8", keep_default_na=False)
        kelime_liste = set(tum_veriler["kelime"])
        
        if self.KELIME_SOZLUGU == None:
            self.KELIME_SOZLUGU = kelime_liste
        
        return self.KELIME_SOZLUGU
    
    def metindeki_turkce_kelime_sayisini_bul(self, metin):
        metinin_kelime_listesi = self.metindeki_kelimeleri_listele(metin)
        turkce_kelime_sayaci = 0
        
        sozluk_kelime_listesi = self.kelime_sozlugunden_veri_getir()
       
        for kelime in metinin_kelime_listesi:
           if kelime in sozluk_kelime_listesi:
                turkce_kelime_sayaci += 1

        return turkce_kelime_sayaci
    
    def turkce_metni_bul(self, metinler):
        en_iyi_metin = " "
        en_iyi_turkce_kelime_sayisi = 0
        
        for metin in metinler:
            turkce_kelime_sayisi = self.metindeki_turkce_kelime_sayisini_bul(metin)
            
            if turkce_kelime_sayisi > en_iyi_turkce_kelime_sayisi:
                en_iyi_metin = metin
                en_iyi_turkce_kelime_sayisi = turkce_kelime_sayisi
        
        return en_iyi_metin, en_iyi_turkce_kelime_sayisi
    
    def kullanilacak_olan_metni_belirle(self, sifrelenmis_metin):
            metindeki_kelimeler = sifrelenmis_metin.split()
            metindeki_kelime_sayisi = len(metindeki_kelimeler)
            sifrelenmis_metin_parcasi = None
            kullanilacak_metin_parcasi = None
            kullanilacak_ekstra_karakterler_parcasi = None
    
            if metindeki_kelime_sayisi > 40:
                sifrelenmis_metin_parcasi = metindeki_kelimeler[:40]
                sifrelenmis_metin_parcasi = " ".join(sifrelenmis_metin_parcasi)
                sifrelenmis_metin_parcasi, ekstra_karakterler_parcasi = self.metni_normalize_et(sifrelenmis_metin_parcasi)
                
            else:
                sifrelenmis_metin, ekstra_karakterler = self.metni_normalize_et(sifrelenmis_metin)
            
            if sifrelenmis_metin_parcasi is None:
                kullanilacak_metin_parcasi = sifrelenmis_metin
                kullanilacak_ekstra_karakterler_parcasi = ekstra_karakterler
            else:
                kullanilacak_metin_parcasi = sifrelenmis_metin_parcasi
                kullanilacak_ekstra_karakterler_parcasi = ekstra_karakterler_parcasi
                
            return kullanilacak_metin_parcasi, kullanilacak_ekstra_karakterler_parcasi
    
    def sifre_cozucu_turkce_metni_bul(self, sozluk):
        en_iyi_sifre_cozucu = ""
        en_iyi_metin = ""
        en_iyi_turkce_kelime_sayisi = 0
        en_iyi_anahtar = ""
        
        for sifre_cozucu, ziplenmis_metin_anahtar in sozluk.items():
            metin = ziplenmis_metin_anahtar[0]
            turkce_kelime_sayisi = self.metindeki_turkce_kelime_sayisini_bul(metin)
            
            if turkce_kelime_sayisi > en_iyi_turkce_kelime_sayisi:
                en_iyi_metin = metin
                en_iyi_turkce_kelime_sayisi = turkce_kelime_sayisi
                en_iyi_anahtar = ziplenmis_metin_anahtar[1]
                en_iyi_sifre_cozucu = sifre_cozucu
        
        return en_iyi_metin, en_iyi_anahtar, en_iyi_sifre_cozucu
           