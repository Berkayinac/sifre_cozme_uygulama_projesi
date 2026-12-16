import ortak_fonksiyonlar as ortak
import numpy as np
from sabitler import ALFABE

class playfair:
    
    def __init__(self):
        self.ortak_nesne = ortak.ortak_fonksiyonlar()
    
    def sifrele(self, metin, anahtar_kelime):
        tablo, tablo_sozluk = self.tablo_olustur(anahtar_kelime)
        ciftlere_ayrilmis_metin_listesi, ekstra_karakterler = self.ciftlere_ayir(metin)
        sifrelenmis_metin = ""
        
        for cift in ciftlere_ayrilmis_metin_listesi:
            sifrelenmis_metin += self.cifti_degistir(cift, tablo, tablo_sozluk, 1)
        
        return sifrelenmis_metin, ekstra_karakterler
    
    def desifrele(self, sifrelenmis_metin, anahtar_kelime):
        sifrelenmis_metin, ekstra_karakterler = self.metin_harf_degistir(sifrelenmis_metin)
        tablo, tablo_sozluk = self.tablo_olustur(anahtar_kelime)
        metin = self.tablo_desifrele(sifrelenmis_metin, tablo, tablo_sozluk)
        return metin, ekstra_karakterler
    
    def tablo_desifrele(self, sifrelenmis_metin, tablo, tablo_sozluk):
        metin = ""
        for konum in range(0, len(sifrelenmis_metin), 2):
            cift = sifrelenmis_metin[konum: konum + 2]
            metin += self.cifti_degistir(cift, tablo, tablo_sozluk, -1)
        
        metin = self.dolgu_harflerini_sil(metin)
        return metin
            
    def dolgu_harflerini_sil(self, metin):
        dolgu_harfi_eklenen_indexler = []
        metin_liste = list(metin)
            
        for harf_index in range(0, len(metin_liste), 2):
            if harf_index + 2 < len(metin_liste):
                if metin_liste[harf_index] == metin_liste[harf_index + 2]:
                    if metin_liste[harf_index + 1] == "Ö":
                        dolgu_harfi_eklenen_indexler.append(harf_index + 1)
                        
            else:
                if metin_liste[harf_index + 1] == "Ö":
                    dolgu_harfi_eklenen_indexler.append(harf_index + 1)
        
        for dolgu_index in sorted(dolgu_harfi_eklenen_indexler, reverse=True):
            metin_liste.pop(dolgu_index)
        
        return "".join(metin_liste)
            

    # 4x7'lik tam bir matris yapabilmek amacıyla     
    # alfabedeki en az kullanılan harfi değiştirdik.
    def metin_harf_degistir(self, metin):
        metin, ekstra_karakterler = self.ortak_nesne.metni_normalize_et(metin)
        metin = metin.replace("J", "C")
        return metin, ekstra_karakterler    
            
    def tablo_olustur(self, anahtar_kelime):
        anahtar_kelime, _ = self.metin_harf_degistir(anahtar_kelime)
        tablo_metin = ""
        tablo_sozluk = {}
        satir_sayisi = 4
        sutun_sayisi = 7
        
        playfair_alfabesi = ALFABE.replace("J","")

        for harf in anahtar_kelime:
            if harf not in tablo_metin:
                tablo_metin += harf
                
        for harf in playfair_alfabesi:
            if harf not in tablo_metin:
                tablo_metin += harf
                
        tablo_matris = np.full((satir_sayisi,sutun_sayisi), "x")
        
        sayac = 0
        for satir in range(satir_sayisi):
            for sutun in range(sutun_sayisi):
                tablo_matris[satir,sutun] = tablo_metin[sayac]
                tablo_sozluk[tablo_metin[sayac]] = (satir, sutun)
                sayac += 1
                
        return tablo_matris, tablo_sozluk
    
    # Playfair ciftlere ayrılarak kontrol edilen bir şifrelemedir.
    # eğer ki aynı harf yan yana geldiyse "Ö" dolgu harfi bunların arasına eklenir
    # eğer ki son harf tek kaldıysa bu harfin sonuna "Ö" dolgu harfi eklenir.
    # DİKKAT -> Dİ KÖ KA TÖ
    def ciftlere_ayir(self, metin):
        metin, ekstra_karakterler = self.metin_harf_degistir(metin)
        cift_listesi = []
        
        harf_index = 0
        while harf_index < len(metin):
            
            if harf_index + 1 < len(metin):
                if metin[harf_index] != metin[harf_index + 1]:
                    cift_listesi.append(metin[harf_index] + metin[harf_index + 1])
                    harf_index += 2
                
                else:
                    cift_listesi.append(metin[harf_index] + "Ö")
                    harf_index += 1
            
            elif harf_index == len(metin) - 1:
                cift_listesi.append(metin[harf_index] + "Ö")
                harf_index += 1
        
        return cift_listesi, ekstra_karakterler
    
    def cifti_degistir(self, cift, matris_tablo, tablo_sozluk, yon):
        ilk_harf_satir, ilk_harf_sutun = tablo_sozluk[cift[0]]
        ikinci_harf_satir, ikinci_harf_sutun = tablo_sozluk[cift[1]]
        
        tablo_satir_sayisi = 4
        tablo_sutun_sayisi = 7
        
        # aynı satırdalarsa sifrelenecekse harfin sutunu bir sağa kaydırılır deşifrelenecekse bir sola kaydırılır.
        if ilk_harf_satir == ikinci_harf_satir:
            ilk_harf_sutun = (ilk_harf_sutun + yon) % tablo_sutun_sayisi
            ikinci_harf_sutun = (ikinci_harf_sutun + yon) % tablo_sutun_sayisi
        
        # aynı sutundalarsa sifrelencekse harfin satiri bir alta kaydırılır deşifrelenecekse bir üste kaydırılır.
        elif ilk_harf_sutun == ikinci_harf_sutun:
            ilk_harf_satir = (ilk_harf_satir + yon) % tablo_satir_sayisi
            ikinci_harf_satir = (ikinci_harf_satir + yon) % tablo_satir_sayisi
            
        # ikiside değilse dikdörtgen yapılıyor ve sutunlar yer değiştiriliyor.
        else:
            ilk_harf_sutun, ikinci_harf_sutun = ikinci_harf_sutun, ilk_harf_sutun
        
        yeni_ilk_harf = matris_tablo[ilk_harf_satir, ilk_harf_sutun]
        yeni_ikinci_harf = matris_tablo[ikinci_harf_satir, ikinci_harf_sutun]
        
        return yeni_ilk_harf + yeni_ikinci_harf
    
    def veri_tablosundan_anahtar_kelimeleri_getir(self):
        anahtar_kelimeler = self.ortak_nesne.kelime_sozlugunden_veri_getir()
        filtrelenen_anahtar_kelimeler = set()
        
        filtreli_filtresiz_anahtar_ikilileri = set()
        
        for anahtar_kelime in anahtar_kelimeler:
            filtrelenmis_anahtar = ""
            for harf in anahtar_kelime:
                if harf not in filtrelenmis_anahtar:
                    filtrelenmis_anahtar += harf
            
            filtrelenen_anahtar_kelimeler.add(filtrelenmis_anahtar)
            filtreli_filtresiz_anahtar_ikilileri.add((filtrelenmis_anahtar, anahtar_kelime))
                
        return filtrelenen_anahtar_kelimeler, filtreli_filtresiz_anahtar_ikilileri
                
    
    def anahtarsiz_desifrele(self, sifrelenmis_metin):
        metin_listesi = []
        kullanilacak_metin_parcasi, kullanilacak_ekstra_karakterler_parcasi = self.kullanilacak_olan_metni_belirle(sifrelenmis_metin)
        if len(kullanilacak_metin_parcasi) % 2 == 1:
            return "Metindeki toplam harf sayısı tek olduğu için playfair için uygun değil", "Metindeki toplam harf sayısı tek olduğu için playfair için uygun değil"
            
        anahtar_kelimeler, filtreli_filtresiz_anahtar_ikilileri = self.veri_tablosundan_anahtar_kelimeleri_getir()
        
        for anahtar_kelime in anahtar_kelimeler:
            tahmin_metin, _ = self.desifrele(kullanilacak_metin_parcasi, anahtar_kelime)
            metin_listesi.append((tahmin_metin, anahtar_kelime))
        
        en_iyi_metin, anahtar_kelime = self.playfair_turkce_metni_bul(metin_listesi, kullanilacak_ekstra_karakterler_parcasi)
        
        if en_iyi_metin == "Uygun metin bulunmadı" or anahtar_kelime == "Uygun anahtar kelime bulunamadı":
            return (en_iyi_metin, anahtar_kelime)
        
        for filtreli_anahtar, filtresiz_anahtar in filtreli_filtresiz_anahtar_ikilileri:
            if filtreli_anahtar == anahtar_kelime:
                anahtar_kelime = filtresiz_anahtar
                break

        en_iyi_metin, ekstra_karakterler = self.desifrele(sifrelenmis_metin, anahtar_kelime)
        en_iyi_metin = self.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(en_iyi_metin, ekstra_karakterler)
        
        return (en_iyi_metin, anahtar_kelime)

    def kullanilacak_olan_metni_belirle(self, sifrelenmis_metin):
        metindeki_kelimeler = sifrelenmis_metin.split()
        metindeki_kelime_sayisi = len(metindeki_kelimeler)
        sifrelenmis_metin_parcasi = None
        kullanilacak_metin_parcasi = None
        kullanilacak_ekstra_karakterler_parcasi = None

        if metindeki_kelime_sayisi > 40:
            sifrelenmis_metin_parcasi = metindeki_kelimeler[:40]
            sifrelenmis_metin_parcasi = " ".join(sifrelenmis_metin_parcasi)
            sifrelenmis_metin_parcasi, ekstra_karakterler_parcasi = self.metin_harf_degistir(sifrelenmis_metin_parcasi)
            if len(sifrelenmis_metin_parcasi) % 2 == 1:
                sifrelenmis_metin_parcasi = list(sifrelenmis_metin_parcasi) 
                sifrelenmis_metin_parcasi.pop()
                sifrelenmis_metin_parcasi = "".join(sifrelenmis_metin_parcasi)
        else:
            sifrelenmis_metin, ekstra_karakterler = self.metin_harf_degistir(sifrelenmis_metin)
        
        if sifrelenmis_metin_parcasi is None:
            kullanilacak_metin_parcasi = sifrelenmis_metin
            kullanilacak_ekstra_karakterler_parcasi = ekstra_karakterler
        else:
            kullanilacak_metin_parcasi = sifrelenmis_metin_parcasi
            kullanilacak_ekstra_karakterler_parcasi = ekstra_karakterler_parcasi
            
        return kullanilacak_metin_parcasi, kullanilacak_ekstra_karakterler_parcasi
    
    def playfair_turkce_metni_bul(self, ziplenmis_metinler, ekstra_karakterler):
        metinler = []
        en_iyi_metin = ""
        for metin, anahtar_kelime in ziplenmis_metinler:
            metin = self.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(metin, ekstra_karakterler)
            metinler.append(metin)
            
        metin, _ = self.ortak_nesne.turkce_metni_bul(metinler)
        en_iyi_metin = metin
            
        kontrol_metin, _ = self.ortak_nesne.metni_normalize_et(metin)
            
        for metin, anahtar_kelime in ziplenmis_metinler:
            if kontrol_metin == metin:
                return (en_iyi_metin, anahtar_kelime)
        
        return "Uygun metin bulunmadı", "Uygun anahtar kelime bulunamadı"


if __name__ == "__main__":  
    playfair_nesne = playfair()

    tablo = playfair_nesne.tablo_olustur("ANAHTAR")

    yeni_metin = ("Bir zamanlar küçük bir kasabanın kenarında yaşayan genç bir adam vardı. Her sabah erkenden uyanır, penceresinden görünen dağları izler ve hayatının bir gün değişeceğine inanırdı. Kasabada herkes birbirini tanır, günler birbirine benzeyen bir düzen içinde geçerdi. Ancak genç adamın içinde, kimsenin bilmediği büyük bir merak ve keşfetme arzusu vardı. Bir gün evinin tavan arasında eski bir sandık buldu. Sandığın içinde sararmış haritalar, birkaç mektup ve üzerinde garip semboller bulunan küçük bir defter duruyordu. Defteri açtığında ilk sayfada yalnızca şu cümle yazıyordu: Aradığın şey, cesaret edemediğin yolun sonunda seni bekliyor. Bu sözler onun zihninden çıkmıyor,geceleri uyumasına bile engel oluyordu. Birkaç gün boyunca defterin içindeki sembolleri inceleyerek ne anlama geldiklerini çözmeye çalıştı. Sonunda haritalardan birinin kasabanın kuzeyindeki terk edilmiş ormanı gösterdiğini fark etti. Ertesi sabah çantasına biraz yiyecek, su ve defteri koyarak yola çıktı. Ormana girdiğinde ağaçlar o kadar sıkydı ki güneş ışığı bile yere ulaşmakta zorlanıyordu. Bir süre ilerledikten sonra haritada işaretlenmiş eski bir taş köprüye ulaştı. Köprününaltından akan suyun sesi, ormanın sessizliğini bozuyordu. Köprünün diğer tarafında küçük bir patika bulunuyordu ve patikanın sonunda kayaların arasına gizlenmiş bir kapı vardı. Kapının üzerinde defterde gördüğü sembollerin aynısı işlenmişti. Kapıyı iterek açtığında karşısında karanlık bir tünel belirdi. İçeri girmekten korkmasına rağmen merakına yenik düşerek adım attı.Tünelin duvarlarında eski insanların yaşadığına dair çizimler ve yazılar vardı. Derinlere ilerledikçe hava soğuyor ve sessizlik daha da ağırlaşıyordu. Bir noktada tünel genişleyerek büyük bir yeraltı odasına açıldı. Odanın ortasında taş bir masa ve masanın üzerinde parlayan küçük bir küre bulunuyordu. Küreye dokunduğu anda odanın duvarları ışıkla doldu ve geçmişten görüntüler belirmeye başladı. Görüntülerde kasabanın çok eski zamanlarda büyük bir şehir olduğu ve insanların gelişmiş bir uygarlık kurduğu görülüyordu. Ancak bilinmeyen bir felaket nedeniyle şehir terk edilmiş ve insanlar farklı yerlere dağılmıştı. Genç adam, bulduğu defterin bu uygarlığın son bilgilerini taşıdığını anladı. Küre aniden karardı ve odanın içinde derin bir ses yankılandı. Ses, uygarlığın yeniden doğabilmesi için bilgilerin dünyaya ulaştırılması gerektiğini söylüyordu. Genç adam küreyi alarak tünelden geri döndü ve gün batımına doğru kasabaya ulaştı. Ertesi gün yaşlı öğretmenine bulduklarını anlattı ve defteri gösterdi. Öğretmeni sembolleri görünce şaşkınlıkla ayağa kalktı çünkü bu işaretleri yıllardır araştırıyordu. Birlikte defterdeki bilgileri çözmeye başladılar ve kısa sürede kasabanın geçmişi hakkında birçok gerçeği ortaya çıkardılar. Haber yayıldıkça kasabaya farklı şehirlerden araştırmacılar gelmeye başladı. Genç adam artık sıradan hayatına dönmeyeceğini biliyordu. Ancak keşfettiği şeyin yalnızca geçmişe ait olmadığını, geleceği de değiştirebileceğini düşünüyordu. Yıllar sonra kasaba büyük bir araştırma merkezine dönüştü ve dünyanın dört bir yanından insanlar buraya gelmeye başladı. Genç adam ise bütün bu gelişmelerin ortasında hâlâ ilk günkü merakını koruyordu. Çünkü onun için en büyük ödül, bulduğu hazineler değil, bilinmeyene doğru atılan ilk adımın heyecanıydı.")

    #yeni_metin = "Bir zamanlar küçük dikkatli bir insan vardır."

    sifrelenmis_metin, ekstra_karakterler = playfair_nesne.sifrele(yeni_metin, "ANAHTAR")
    sifrelenmis_metin = playfair_nesne.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(sifrelenmis_metin, ekstra_karakterler)


    metin, ekstra_karakterler = playfair_nesne.desifrele(sifrelenmis_metin, "ANAHTAR")
    metin = playfair_nesne.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(metin, ekstra_karakterler)

    print(sifrelenmis_metin)

    print("*******************")

    print(metin)
    print("*******************")

    metin, anahtar_kelime = playfair_nesne.anahtarsiz_desifrele(sifrelenmis_metin)
    print(metin)
    print(anahtar_kelime)
