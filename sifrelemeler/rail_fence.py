import ortak_fonksiyonlar as ortak

class rail_fence:
    def __init__(self):
        self.ortak_nesne = ortak.ortak_fonksiyonlar()
    
    def sifrele(self, metin, ray_sayisi):
        metin, ekstra_karakterler = self.ortak_nesne.metni_normalize_et(metin)
        sifrelenmis_metin_liste = []
        
        siralama = self.raydaki_elemanlarin_okuma_sirasi(len(metin), ray_sayisi)
        
        for sira in siralama:
            sifrelenmis_metin_liste.append(metin[sira])
            
        return "".join(sifrelenmis_metin_liste), ekstra_karakterler

    def desifrele(self, sifrelenmis_metin, ray_sayisi):
        sifrelenmis_metin, ekstra_karakterler = self.ortak_nesne.metni_normalize_et(sifrelenmis_metin)
        metin_liste = ["?"] * len(sifrelenmis_metin)
        siralama = self.raydaki_elemanlarin_okuma_sirasi(len(sifrelenmis_metin), ray_sayisi)
        
        for sira in range(len(sifrelenmis_metin)):
            metin_liste[siralama[sira]] = sifrelenmis_metin[sira]
        
        return "".join(metin_liste), ekstra_karakterler
    
    def ray_sayisi_olmadan_desifrele(self, sifrelenmis_metin):
        sifrelenmis_metin, ekstra_karakterler = self.ortak_nesne.metni_normalize_et(sifrelenmis_metin)
        cozulmus_metinler_listesi = []
        minimum_ray_sayisi = 2
        maksimum_ray_sayisi = 100

        for ray_sayisi in range(minimum_ray_sayisi, maksimum_ray_sayisi + 1):
            metin, _ = self.desifrele(sifrelenmis_metin, ray_sayisi)
            cozulmus_metinler_listesi.append((metin, ray_sayisi))
            
        en_iyi_metin, en_iyi_ray_sayisi = self.rail_fence_turkce_metni_bul(cozulmus_metinler_listesi, ekstra_karakterler)
        return (en_iyi_metin, en_iyi_ray_sayisi)
    
    def elemanlarin_ray_konumu_zigzag_deseni(self, metin_uzunlugu, ray_sayisi):
        ray = 0
        yon = 1
        konum_listesi = ["?"] * metin_uzunlugu
        for index in range(metin_uzunlugu):
            if ray == 0:
                yon = 1
            elif ray == ray_sayisi - 1:
                yon = -1
            konum_listesi[index] = ray
            ray += yon

        return konum_listesi
    
    def raydaki_elemanlarin_okuma_sirasi(self, metin_uzunlugu, ray_sayisi):
        raydaki_elemanlarin_konumlari = self.elemanlarin_ray_konumu_zigzag_deseni(metin_uzunlugu, ray_sayisi)
        sira = []
        for ray in range(ray_sayisi):
            for konum in range(metin_uzunlugu):
                if raydaki_elemanlarin_konumlari[konum] == ray:
                    sira.append(konum)
                    
        return sira
    
    def rail_fence_turkce_metni_bul(self, ziplenmis_metinler, ekstra_karakterler):
        metinler = []
        en_iyi_metin = ""
        for metin, ray_sayisi in ziplenmis_metinler:
            metin = self.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(metin, ekstra_karakterler)
            metinler.append(metin)
        
        metin, _ = self.ortak_nesne.turkce_metni_bul(metinler)
        en_iyi_metin = metin
        
        kontrol_metin, _ = self.ortak_nesne.metni_normalize_et(metin)
        
        for metin, ray_sayisi in ziplenmis_metinler:
            if kontrol_metin == metin:
                return (en_iyi_metin, ray_sayisi)
        
        return "Uygun metin bulunmadı", "Uygun ray sayısı bulunamadı"
                    


if __name__ == "__main__":     
    rail = rail_fence()

    yeni_metin = ("Bir zamanlar küçük bir kasabanın kenarında yaşayan genç bir adam vardı. Her sabah erkenden uyanır, penceresinden görünen dağları izler ve hayatının bir gün değişeceğine inanırdı. Kasabada herkes birbirini tanır, günler birbirine benzeyen bir düzen içinde geçerdi. Ancak genç adamın içinde, kimsenin bilmediği büyük bir merak ve keşfetme arzusu vardı. Bir gün evinin tavan arasında eski bir sandık buldu. Sandığın içinde sararmış haritalar, birkaç mektup ve üzerinde garip semboller bulunan küçük bir defter duruyordu. Defteri açtığında ilk sayfada yalnızca şu cümle yazıyordu: Aradığın şey, cesaret edemediğin yolun sonunda seni bekliyor. Bu sözler onun zihninden çıkmıyor,geceleri uyumasına bile engel oluyordu. Birkaç gün boyunca defterin içindeki sembolleri inceleyerek ne anlama geldiklerini çözmeye çalıştı. Sonunda haritalardan birinin kasabanın kuzeyindeki terk edilmiş ormanı gösterdiğini fark etti. Ertesi sabah çantasına biraz yiyecek, su ve defteri koyarak yola çıktı. Ormana girdiğinde ağaçlar o kadar sıkydı ki güneş ışığı bile yere ulaşmakta zorlanıyordu. Bir süre ilerledikten sonra haritada işaretlenmiş eski bir taş köprüye ulaştı. Köprününaltından akan suyun sesi, ormanın sessizliğini bozuyordu. Köprünün diğer tarafında küçük bir patika bulunuyordu ve patikanın sonunda kayaların arasına gizlenmiş bir kapı vardı. Kapının üzerinde defterde gördüğü sembollerin aynısı işlenmişti. Kapıyı iterek açtığında karşısında karanlık bir tünel belirdi. İçeri girmekten korkmasına rağmen merakına yenik düşerek adım attı.Tünelin duvarlarında eski insanların yaşadığına dair çizimler ve yazılar vardı. Derinlere ilerledikçe hava soğuyor ve sessizlik daha da ağırlaşıyordu. Bir noktada tünel genişleyerek büyük bir yeraltı odasına açıldı. Odanın ortasında taş bir masa ve masanın üzerinde parlayan küçük bir küre bulunuyordu. Küreye dokunduğu anda odanın duvarları ışıkla doldu ve geçmişten görüntüler belirmeye başladı. Görüntülerde kasabanın çok eski zamanlarda büyük bir şehir olduğu ve insanların gelişmiş bir uygarlık kurduğu görülüyordu. Ancak bilinmeyen bir felaket nedeniyle şehir terk edilmiş ve insanlar farklı yerlere dağılmıştı. Genç adam, bulduğu defterin bu uygarlığın son bilgilerini taşıdığını anladı. Küre aniden karardı ve odanın içinde derin bir ses yankılandı. Ses, uygarlığın yeniden doğabilmesi için bilgilerin dünyaya ulaştırılması gerektiğini söylüyordu. Genç adam küreyi alarak tünelden geri döndü ve gün batımına doğru kasabaya ulaştı. Ertesi gün yaşlı öğretmenine bulduklarını anlattı ve defteri gösterdi. Öğretmeni sembolleri görünce şaşkınlıkla ayağa kalktı çünkü bu işaretleri yıllardır araştırıyordu. Birlikte defterdeki bilgileri çözmeye başladılar ve kısa sürede kasabanın geçmişi hakkında birçok gerçeği ortaya çıkardılar. Haber yayıldıkça kasabaya farklı şehirlerden araştırmacılar gelmeye başladı. Genç adam artık sıradan hayatına dönmeyeceğini biliyordu. Ancak keşfettiği şeyin yalnızca geçmişe ait olmadığını, geleceği de değiştirebileceğini düşünüyordu. Yıllar sonra kasaba büyük bir araştırma merkezine dönüştü ve dünyanın dört bir yanından insanlar buraya gelmeye başladı. Genç adam ise bütün bu gelişmelerin ortasında hâlâ ilk günkü merakını koruyordu. Çünkü onun için en büyük ödül, bulduğu hazineler değil, bilinmeyene doğru atılan ilk adımın heyecanıydı.")
    #yeni_metin = ("Bir zamanlar küçük bir kasabanın kenarında yaşayan genç bir adam vardı.")
    sifrelenmis_metin, ekstra_karakterler = rail.sifrele(yeni_metin, 10)
    sifrelenmis_metin = rail.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(sifrelenmis_metin, ekstra_karakterler)
    sonuc = rail.ray_sayisi_olmadan_desifrele(sifrelenmis_metin)
    print(sonuc)