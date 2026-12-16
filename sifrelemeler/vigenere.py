import ortak_fonksiyonlar as ortak
from sabitler import ALFABE

class vigenere:
    def __init__(self):
        self.ortak_nesne = ortak.ortak_fonksiyonlar()
    
    def temel_vigenere(self, metin, sifreleme_anahtar, islem):
        anahtar_harf_sirasi = 0
        sifrelenmis_metin = ""
        sifreli_metin_liste = []

        for harf in metin:
            if anahtar_harf_sirasi == len(sifreleme_anahtar):
                anahtar_harf_sirasi = 0
            
            harf_index = ALFABE.index(harf)
            anahtar_harf_index = ALFABE.index(sifreleme_anahtar[anahtar_harf_sirasi])
            
            if islem == "+":
                sifreli_harf_index = (harf_index + anahtar_harf_index) % len(ALFABE)
            else:
                sifreli_harf_index = (harf_index - anahtar_harf_index) % len(ALFABE)
            
            sifreli_metin_liste.append(ALFABE[sifreli_harf_index])
            anahtar_harf_sirasi += 1
        
        sifrelenmis_metin = "".join(sifreli_metin_liste)
        return sifrelenmis_metin
    
    def sifrele(self, sifrelenecek_metin, sifreleme_anahtar):
        sifrelenecek_metin, ekstra_karakterler = self.ortak_nesne.metni_normalize_et(sifrelenecek_metin)
        return self.temel_vigenere(sifrelenecek_metin, sifreleme_anahtar, "+"), ekstra_karakterler
        
    def desifrele(self, cozulecek_metin, sifreleme_anahtar):
        return self.temel_vigenere(cozulecek_metin, sifreleme_anahtar, "-")
    
    def kullanilacak_olan_metni_belirle(self, sifrelenmis_metin):
        metindeki_kelimeler = sifrelenmis_metin.split()
        metindeki_kelime_sayisi = len(metindeki_kelimeler)
        sifrelenmis_metin_parcasi = None
        kullanilacak_metin_parcasi = None
        kullanilacak_ekstra_karakterler_parcasi = None

        if metindeki_kelime_sayisi > 40:
            sifrelenmis_metin_parcasi = metindeki_kelimeler[:40]
            sifrelenmis_metin_parcasi = " ".join(sifrelenmis_metin_parcasi)
            sifrelenmis_metin_parcasi, ekstra_karakterler_parcasi = self.ortak_nesne.metni_normalize_et(sifrelenmis_metin_parcasi)
        else:
            sifrelenmis_metin, ekstra_karakterler = self.ortak_nesne.metni_normalize_et(sifrelenmis_metin)
        
        if sifrelenmis_metin_parcasi is None:
            kullanilacak_metin_parcasi = sifrelenmis_metin
            kullanilacak_ekstra_karakterler_parcasi = ekstra_karakterler
        else:
            kullanilacak_metin_parcasi = sifrelenmis_metin_parcasi
            kullanilacak_ekstra_karakterler_parcasi = ekstra_karakterler_parcasi
            
        return kullanilacak_metin_parcasi, kullanilacak_ekstra_karakterler_parcasi
        
    def kaba_kuvvet_desifrele(self, sifrelenmis_metin):
        metinler = []
        sifrelenmis_metin_kopya = sifrelenmis_metin
        
        kullanilacak_metin_parcasi, kullanilacak_ekstra_karakterler_parcasi = self.kullanilacak_olan_metni_belirle(sifrelenmis_metin)

        anahtar_kelimeler = self.ortak_nesne.kelime_sozlugunden_veri_getir()
        
        for anahtar_kelime in anahtar_kelimeler:
            metin = self.desifrele(kullanilacak_metin_parcasi, anahtar_kelime)
            metinler.append((metin, anahtar_kelime))
        
        metin, anahtar_kelime = self.vigenere_turkce_metni_bul(metinler, kullanilacak_ekstra_karakterler_parcasi)
        
        if metin == "Uygun metin bulunmadı" or anahtar_kelime == "Uygun anahtar kelime bulunamadı":
            return (metin, anahtar_kelime)
        
        else:
            sifrelenmis_metin_kopya, ekstra_karakterler = self.ortak_nesne.metni_normalize_et(sifrelenmis_metin_kopya)
            metin = self.desifrele(sifrelenmis_metin_kopya, anahtar_kelime)
            metin = self.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(metin, ekstra_karakterler)
            
        return metin, anahtar_kelime
    
    def vigenere_turkce_metni_bul(self, ziplenmis_metinler, ekstra_karakterler):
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

    vigenere_nesne = vigenere()

    yeni_metin = "Bir zamanlar küçük bir kasabanın kenarında yaşayan genç bir adam vardı. Her sabah erkenden uyanır, penceresinden görünen dağları izler ve hayatının bir gün değişeceğine inanırdı. Kasabada herkes birbirini tanır, günler birbirine benzeyen bir düzen içinde geçerdi. Ancak genç adamın içinde, kimsenin bilmediği büyük bir merak ve keşfetme arzusu vardı. Bir gün evinin tavan arasında eski bir sandık buldu. Sandığın içinde sararmış haritalar, birkaç mektup ve üzerinde garip semboller bulunan küçük bir defter duruyordu. Defteri açtığında ilk sayfada yalnızca şu cümle yazıyordu: Aradığın şey, cesaret edemediğin yolun sonunda seni bekliyor. Bu sözler onun zihninden çıkmıyor,geceleri uyumasına bile engel oluyordu. Birkaç gün boyunca defterin içindeki sembolleri inceleyerek ne anlama geldiklerini çözmeye çalıştı. Sonunda haritalardan birinin kasabanın kuzeyindeki terk edilmiş ormanı gösterdiğini fark etti. Ertesi sabah çantasına biraz yiyecek, su ve defteri koyarak yola çıktı. Ormana girdiğinde ağaçlar o kadar sıkydı ki güneş ışığı bile yere ulaşmakta zorlanıyordu. Bir süre ilerledikten sonra haritada işaretlenmiş eski bir taş köprüye ulaştı. Köprününaltından akan suyun sesi, ormanın sessizliğini bozuyordu. Köprünün diğer tarafında küçük bir patika bulunuyordu ve patikanın sonunda kayaların arasına gizlenmiş bir kapı vardı. Kapının üzerinde defterde gördüğü sembollerin aynısı işlenmişti. Kapıyı iterek açtığında karşısında karanlık bir tünel belirdi. İçeri girmekten korkmasına rağmen merakına yenik düşerek adım attı.Tünelin duvarlarında eski insanların yaşadığına dair çizimler ve yazılar vardı. Derinlere ilerledikçe hava soğuyor ve sessizlik daha da ağırlaşıyordu. Bir noktada tünel genişleyerek büyük bir yeraltı odasına açıldı. Odanın ortasında taş bir masa ve masanın üzerinde parlayan küçük bir küre bulunuyordu. Küreye dokunduğu anda odanın duvarları ışıkla doldu ve geçmişten görüntüler belirmeye başladı. Görüntülerde kasabanın çok eski zamanlarda büyük bir şehir olduğu ve insanların gelişmiş bir uygarlık kurduğu görülüyordu. Ancak bilinmeyen bir felaket nedeniyle şehir terk edilmiş ve insanlar farklı yerlere dağılmıştı. Genç adam, bulduğu defterin bu uygarlığın son bilgilerini taşıdığını anladı. Küre aniden karardı ve odanın içinde derin bir ses yankılandı. Ses, uygarlığın yeniden doğabilmesi için bilgilerin dünyaya ulaştırılması gerektiğini söylüyordu. Genç adam küreyi alarak tünelden geri döndü ve gün batımına doğru kasabaya ulaştı. Ertesi gün yaşlı öğretmenine bulduklarını anlattı ve defteri gösterdi. Öğretmeni sembolleri görünce şaşkınlıkla ayağa kalktı çünkü bu işaretleri yıllardır araştırıyordu. Birlikte defterdeki bilgileri çözmeye başladılar ve kısa sürede kasabanın geçmişi hakkında birçok gerçeği ortaya çıkardılar. Haber yayıldıkça kasabaya farklı şehirlerden araştırmacılar gelmeye başladı. Genç adam artık sıradan hayatına dönmeyeceğini biliyordu. Ancak keşfettiği şeyin yalnızca geçmişe ait olmadığını, geleceği de değiştirebileceğini düşünüyordu. Yıllar sonra kasaba büyük bir araştırma merkezine dönüştü ve dünyanın dört bir yanından insanlar buraya gelmeye başladı. Genç adam ise bütün bu gelişmelerin ortasında hala ilk günkü merakını koruyordu. Çünkü onun için en büyük ödül, bulduğu hazineler değil, bilinmeyene doğru atılan ilk adımın heyecanıydı."

    #sifrelenmis_metin, ekstra_karakterler = vigenere_nesne.sifrele("Şifre bilimi, bilgiyi yetkisiz kişilerden korumak için kullanılan yöntemleri inceleyen eski bir bilim dalıdır.", "GİZLİLİK")
    sifrelenmis_metin, ekstra_karakterler = vigenere_nesne.sifrele(yeni_metin, "GİZLİLİK")
    cozulmus_metin = vigenere_nesne.desifrele(sifrelenmis_metin, "GİZLİLİK")

    sifrelenmis_metin = vigenere_nesne.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(sifrelenmis_metin, ekstra_karakterler)
    cozulmus_metin = vigenere_nesne.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(cozulmus_metin, ekstra_karakterler)

    print("Şifrelenmiş Metin:", sifrelenmis_metin)
    print("*************************************")
    print("*************************************")

    print("Çözülmüş Metin:", cozulmus_metin)
    print("*************************************")
    print("*************************************")

    print("KABA KUVVET VİGENERE Çözülmüş Metin:", vigenere_nesne.kaba_kuvvet_desifrele(sifrelenmis_metin))