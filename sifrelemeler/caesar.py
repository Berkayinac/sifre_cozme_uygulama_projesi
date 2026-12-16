from sabitler import ALFABE
import ortak_fonksiyonlar as ortak

class caesar():
    def __init__(self):
        self.ortak_nesne = ortak.ortak_fonksiyonlar()
    
    def temel_caesar(self, metin, anahtar, islem):
        metin, ekstra_karakterler = self.ortak_nesne.metni_normalize_et(metin)
        degisen_metin = ""
                
        if anahtar % len(ALFABE) == 0:
            return metin, ekstra_karakterler
                
        for harf in metin:
            harfin_indexi = ALFABE.index(harf)
            
            if islem == "+":
                degisen_harfin_indexi = (harfin_indexi + anahtar) % len(ALFABE)
            else:
                degisen_harfin_indexi = (harfin_indexi - anahtar) % len(ALFABE)
            
            degisen_metin += ALFABE[degisen_harfin_indexi]
                
        return degisen_metin, ekstra_karakterler
    
    
    def sifreleme(self, sifrelenecek_metin, anahtar):
        return self.temel_caesar(sifrelenecek_metin, anahtar, "+")


    def desifreleme(self, cozulecek_metin, anahtar):
        return self.temel_caesar(cozulecek_metin, anahtar, "-")
    
    def kaba_kuvvet_desifreleme(self, cozulecek_metin):
        metinler = []
        
        kullanilacak_cozulecek_metin, kullanilacak_ekstra_karakterler = self.ortak_nesne.kullanilacak_olan_metni_belirle(cozulecek_metin)
        
        for anahtar in range(len(ALFABE)):
            cozulmus_metin, _ = self.desifreleme(kullanilacak_cozulecek_metin, anahtar)
            metinler.append((cozulmus_metin, anahtar))
        
        _, son_anahtar = self.caesar_turkce_metni_bul(metinler, kullanilacak_ekstra_karakterler)
        
        cozulmus_metin, ekstra_karakterler = self.desifreleme(cozulecek_metin, son_anahtar)
        cozulmus_metin = self.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(cozulmus_metin, ekstra_karakterler)
        
        return cozulmus_metin, son_anahtar
    
    
    def caesar_turkce_metni_bul(self, ziplenmis_metinler, ekstra_karakterler):
        metinler = []
        en_iyi_metin = ""
        for metin, anahtar in ziplenmis_metinler:
            metin = self.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(metin, ekstra_karakterler)
            metinler.append(metin)
        
        metin, _ = self.ortak_nesne.turkce_metni_bul(metinler)
        en_iyi_metin = metin
        
        kontrol_metin, _ = self.ortak_nesne.metni_normalize_et(metin)
        
        for metin, anahtar in ziplenmis_metinler:
            if kontrol_metin == metin:
                return (en_iyi_metin, anahtar)
        
        return "Uygun metin bulunmadı", "Uygun anahtar bulunamadı"
    


if __name__ == "__main__": 

    caesar_nesne = caesar()
    anahtar = 17

    #sifrele, sifrele_ekstra_karakterler = caesar_nesne.sifreleme("Bir zamanlar küçük bir kasabanın kenarında yaşayan genç bir adam vardı.", anahtar)
    sifrele, sifrele_ekstra_karakterler = caesar_nesne.sifreleme("Bir zamanlar küçük bir kasabanın kenarında yaşayan genç bir adam vardı. Her sabah erkenden uyanır, penceresinden görünen dağları izler ve hayatının bir gün değişeceğine inanırdı. Kasabada herkes birbirini tanır, günler birbirine benzeyen bir düzen içinde geçerdi. Ancak genç adamın içinde, kimsenin bilmediği büyük bir merak ve keşfetme arzusu vardı. Bir gün evinin tavan arasında eski bir sandık buldu. Sandığın içinde sararmış haritalar, birkaç mektup ve üzerinde garip semboller bulunan küçük bir defter duruyordu. Defteri açtığında ilk sayfada yalnızca şu cümle yazıyordu: Aradığın şey, cesaret edemediğin yolun sonunda seni bekliyor. Bu sözler onun zihninden çıkmıyor,geceleri uyumasına bile engel oluyordu. Birkaç gün boyunca defterin içindeki sembolleri inceleyerek ne anlama geldiklerini çözmeye çalıştı. Sonunda haritalardan birinin kasabanın kuzeyindeki terk edilmiş ormanı gösterdiğini fark etti. Ertesi sabah çantasına biraz yiyecek, su ve defteri koyarak yola çıktı. Ormana girdiğinde ağaçlar o kadar sıkydı ki güneş ışığı bile yere ulaşmakta zorlanıyordu. Bir süre ilerledikten sonra haritada işaretlenmiş eski bir taş köprüye ulaştı. Köprününaltından akan suyun sesi, ormanın sessizliğini bozuyordu. Köprünün diğer tarafında küçük bir patika bulunuyordu ve patikanın sonunda kayaların arasına gizlenmiş bir kapı vardı. Kapının üzerinde defterde gördüğü sembollerin aynısı işlenmişti. Kapıyı iterek açtığında karşısında karanlık bir tünel belirdi. İçeri girmekten korkmasına rağmen merakına yenik düşerek adım attı.Tünelin duvarlarında eski insanların yaşadığına dair çizimler ve yazılar vardı. Derinlere ilerledikçe hava soğuyor ve sessizlik daha da ağırlaşıyordu. Bir noktada tünel genişleyerek büyük bir yeraltı odasına açıldı. Odanın ortasında taş bir masa ve masanın üzerinde parlayan küçük bir küre bulunuyordu. Küreye dokunduğu anda odanın duvarları ışıkla doldu ve geçmişten görüntüler belirmeye başladı. Görüntülerde kasabanın çok eski zamanlarda büyük bir şehir olduğu ve insanların gelişmiş bir uygarlık kurduğu görülüyordu. Ancak bilinmeyen bir felaket nedeniyle şehir terk edilmiş ve insanlar farklı yerlere dağılmıştı. Genç adam, bulduğu defterin bu uygarlığın son bilgilerini taşıdığını anladı. Küre aniden karardı ve odanın içinde derin bir ses yankılandı. Ses, uygarlığın yeniden doğabilmesi için bilgilerin dünyaya ulaştırılması gerektiğini söylüyordu. Genç adam küreyi alarak tünelden geri döndü ve gün batımına doğru kasabaya ulaştı. Ertesi gün yaşlı öğretmenine bulduklarını anlattı ve defteri gösterdi. Öğretmeni sembolleri görünce şaşkınlıkla ayağa kalktı çünkü bu işaretleri yıllardır araştırıyordu. Birlikte defterdeki bilgileri çözmeye başladılar ve kısa sürede kasabanın geçmişi hakkında birçok gerçeği ortaya çıkardılar. Haber yayıldıkça kasabaya farklı şehirlerden araştırmacılar gelmeye başladı. Genç adam artık sıradan hayatına dönmeyeceğini biliyordu. Ancak keşfettiği şeyin yalnızca geçmişe ait olmadığını, geleceği de değiştirebileceğini düşünüyordu. Yıllar sonra kasaba büyük bir araştırma merkezine dönüştü ve dünyanın dört bir yanından insanlar buraya gelmeye başladı. Genç adam ise bütün bu gelişmelerin ortasında hala ilk günkü merakını koruyordu. Çünkü onun için en büyük ödül, bulduğu hazineler değil, bilinmeyene doğru atılan ilk adımın heyecanıydı.", anahtar)
    sifrele = caesar_nesne.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(sifrele, sifrele_ekstra_karakterler)
    print("şifrele -> ", sifrele, " ekstra_karakterler:", sifrele_ekstra_karakterler)

    desifrele, desifrele_ekstra_karakterler = caesar_nesne.desifreleme(sifrele, anahtar)
    desifrele = caesar_nesne.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(desifrele, desifrele_ekstra_karakterler)
    print("desifrele -> ", desifrele, " ekstra_karakterler:", desifrele_ekstra_karakterler)


    desifrelenmis_metin, desifreleme_anahtar = caesar_nesne.kaba_kuvvet_desifreleme(sifrele)
    print("kaba_kuvvet_desifreleme: ", desifrelenmis_metin, "anahtar: ", desifreleme_anahtar)
