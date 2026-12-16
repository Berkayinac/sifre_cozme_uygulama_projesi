import ortak_fonksiyonlar as ortak
from sabitler import ALFABE

class affine:
    def __init__(self):
        self.ortak_nesne = ortak.ortak_fonksiyonlar()
    
    def temel_affine(self, metin, carpan, eklenen, islem):        
        metin, ekstra_karakterler = self.ortak_nesne.metni_normalize_et(metin)
        son_metin = ""
        
        for harf in metin:
            harf_index = ALFABE.index(harf)
            if islem == "+":
                son_harf_index = ((harf_index * carpan) + eklenen) % len(ALFABE)
            else:
                carpan_tersi = pow(carpan, -1, len(ALFABE))
                son_harf_index = ((harf_index - eklenen) * carpan_tersi) % len(ALFABE)
            son_metin += ALFABE[son_harf_index]
        
        return son_metin, ekstra_karakterler
    
    def sifrele(self, sifrelenecek_metin, carpan, eklenen):
        return self.temel_affine(sifrelenecek_metin, carpan, eklenen, "+")
    
    def desifrele(self, sifrelenecek_metin, carpan, eklenen):
        return self.temel_affine(sifrelenecek_metin, carpan, eklenen, "-")
    
    def kaba_kuvvet_desifreleme(self, cozulecek_metin):
        metinler = []
        
        kullanilacak_cozulecek_metin, kullanilacak_ekstra_karakterler = self.ortak_nesne.kullanilacak_olan_metni_belirle(cozulecek_metin)
        
        for carpan in range(1, len(ALFABE)):
            for eklenen in range(0, len(ALFABE)):
                metin, _ = self.desifrele(kullanilacak_cozulecek_metin, carpan, eklenen)
                metinler.append((metin, (carpan, eklenen)))
        
        _, son_carpan_eklenen_zip = self.affine_turkce_metni_bul(metinler, kullanilacak_ekstra_karakterler)
        
        cozulmus_metin, ekstra_karakterler = self.desifrele(cozulecek_metin, son_carpan_eklenen_zip[0], son_carpan_eklenen_zip[1])
        cozulmus_metin = self.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(cozulmus_metin, ekstra_karakterler)
        
        return cozulmus_metin, son_carpan_eklenen_zip
        
    
    def affine_turkce_metni_bul(self, ziplenmis_metinler, ekstra_karakterler):
        metinler = []
        en_iyi_metin = ""
        for metin, (carpan, eklenen) in ziplenmis_metinler:
            metin = self.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(metin, ekstra_karakterler)
            metinler.append(metin)
        
        metin, _ = self.ortak_nesne.turkce_metni_bul(metinler)
        en_iyi_metin = metin
        
        kontrol_metin, _ = self.ortak_nesne.metni_normalize_et(metin)
        
        for metin, (carpan, eklenen) in ziplenmis_metinler:
            if kontrol_metin == metin:
                return (en_iyi_metin, (carpan, eklenen))
        
        return "Uygun metin bulunmadı", "Uygun carpan ve eklenen bulunamadı"


if __name__ == "__main__":    
    affine_nesne = affine()

    yeni_metin = ("Bir zamanlar küçük bir kasabanın kenarında yaşayan genç bir adam vardı. Her sabah erkenden uyanır, penceresinden görünen dağları izler ve hayatının bir gün değişeceğine inanırdı. Kasabada herkes birbirini tanır, günler birbirine benzeyen bir düzen içinde geçerdi. Ancak genç adamın içinde, kimsenin bilmediği büyük bir merak ve keşfetme arzusu vardı. Bir gün evinin tavan arasında eski bir sandık buldu. Sandığın içinde sararmış haritalar, birkaç mektup ve üzerinde garip semboller bulunan küçük bir defter duruyordu. Defteri açtığında ilk sayfada yalnızca şu cümle yazıyordu: Aradığın şey, cesaret edemediğin yolun sonunda seni bekliyor. Bu sözler onun zihninden çıkmıyor,geceleri uyumasına bile engel oluyordu. Birkaç gün boyunca defterin içindeki sembolleri inceleyerek ne anlama geldiklerini çözmeye çalıştı. Sonunda haritalardan birinin kasabanın kuzeyindeki terk edilmiş ormanı gösterdiğini fark etti. Ertesi sabah çantasına biraz yiyecek, su ve defteri koyarak yola çıktı. Ormana girdiğinde ağaçlar o kadar sıkydı ki güneş ışığı bile yere ulaşmakta zorlanıyordu. Bir süre ilerledikten sonra haritada işaretlenmiş eski bir taş köprüye ulaştı. Köprününaltından akan suyun sesi, ormanın sessizliğini bozuyordu. Köprünün diğer tarafında küçük bir patika bulunuyordu ve patikanın sonunda kayaların arasına gizlenmiş bir kapı vardı. Kapının üzerinde defterde gördüğü sembollerin aynısı işlenmişti. Kapıyı iterek açtığında karşısında karanlık bir tünel belirdi. İçeri girmekten korkmasına rağmen merakına yenik düşerek adım attı.Tünelin duvarlarında eski insanların yaşadığına dair çizimler ve yazılar vardı. Derinlere ilerledikçe hava soğuyor ve sessizlik daha da ağırlaşıyordu. Bir noktada tünel genişleyerek büyük bir yeraltı odasına açıldı. Odanın ortasında taş bir masa ve masanın üzerinde parlayan küçük bir küre bulunuyordu. Küreye dokunduğu anda odanın duvarları ışıkla doldu ve geçmişten görüntüler belirmeye başladı. Görüntülerde kasabanın çok eski zamanlarda büyük bir şehir olduğu ve insanların gelişmiş bir uygarlık kurduğu görülüyordu. Ancak bilinmeyen bir felaket nedeniyle şehir terk edilmiş ve insanlar farklı yerlere dağılmıştı. Genç adam, bulduğu defterin bu uygarlığın son bilgilerini taşıdığını anladı. Küre aniden karardı ve odanın içinde derin bir ses yankılandı. Ses, uygarlığın yeniden doğabilmesi için bilgilerin dünyaya ulaştırılması gerektiğini söylüyordu. Genç adam küreyi alarak tünelden geri döndü ve gün batımına doğru kasabaya ulaştı. Ertesi gün yaşlı öğretmenine bulduklarını anlattı ve defteri gösterdi. Öğretmeni sembolleri görünce şaşkınlıkla ayağa kalktı çünkü bu işaretleri yıllardır araştırıyordu. Birlikte defterdeki bilgileri çözmeye başladılar ve kısa sürede kasabanın geçmişi hakkında birçok gerçeği ortaya çıkardılar. Haber yayıldıkça kasabaya farklı şehirlerden araştırmacılar gelmeye başladı. Genç adam artık sıradan hayatına dönmeyeceğini biliyordu. Ancak keşfettiği şeyin yalnızca geçmişe ait olmadığını, geleceği de değiştirebileceğini düşünüyordu. Yıllar sonra kasaba büyük bir araştırma merkezine dönüştü ve dünyanın dört bir yanından insanlar buraya gelmeye başladı. Genç adam ise bütün bu gelişmelerin ortasında hâlâ ilk günkü merakını koruyordu. Çünkü onun için en büyük ödül, bulduğu hazineler değil, bilinmeyene doğru atılan ilk adımın heyecanıydı.")

    #sifrelenmis_metin, ekstra_karakterler = affine_nesne.sifrele("Bir zamanlar küçük bir kasabanın kenarında yaşayan genç bir adam vardı.", 8, 27)
    sifrelenmis_metin, ekstra_karakterler = affine_nesne.sifrele(yeni_metin, 8, 27)
    sifrelenmis_metin = affine_nesne.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(sifrelenmis_metin, ekstra_karakterler)

    print("sifrele:", sifrelenmis_metin, " ekstra_karakterler: ", ekstra_karakterler)
    print("------------")

    desifrele, ekstra_karakterler = affine_nesne.desifrele(sifrelenmis_metin, 8, 27)
    desifrele = affine_nesne.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(desifrele, ekstra_karakterler)
    print("deşifrele: ", desifrele, " ekstra_karakterler: ", ekstra_karakterler)
    print("------------")

    desifrelenmis_metin, desifreleme_anahtar = affine_nesne.kaba_kuvvet_desifreleme(sifrelenmis_metin)
    print("kaba_kuvvet_desifreleme: ", desifrelenmis_metin, "kontrol_anahtar: ", desifreleme_anahtar)