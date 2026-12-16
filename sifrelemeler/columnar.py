import ortak_fonksiyonlar as ortak
from sabitler import ALFABE
import itertools

class columnar:
    def __init__(self):
        self.ortak_nesne = ortak.ortak_fonksiyonlar()
    
    def sifrele(self, metin, sutun_siralamasi):
        metin, ekstra_karakterler = self.ortak_nesne.metni_normalize_et(metin)
        sifrelenmis_metin = ""
        
        sifrelenmis_metin_sutunlari = self.ortak_nesne.metni_sutunlara_ayir(metin, len(sutun_siralamasi))
        
        for konum in sutun_siralamasi:
            sifrelenmis_metin += sifrelenmis_metin_sutunlari[konum]
            
        return sifrelenmis_metin, ekstra_karakterler
                                            
    def desifrele(self, sifrelenmis_metin, sutun_siralamasi):
        sutun_uzunluklari = self.sutun_uzunluklari(len(sifrelenmis_metin), len(sutun_siralamasi))
        sutunlar = ["?"] * len(sutun_siralamasi)
        baslangic_index = 0
        metin = ""
        
        for sutun_sirasi in sutun_siralamasi:
            son_index = baslangic_index + sutun_uzunluklari[sutun_sirasi]
            
            sutunlar[sutun_sirasi] = sifrelenmis_metin[baslangic_index:son_index]
            baslangic_index += sutun_uzunluklari[sutun_sirasi]
            
        for satir in range(sutun_uzunluklari[0]):
            for sutun in range(len(sutunlar)):
                if satir < len(sutunlar[sutun]):
                    metin += sutunlar[sutun][satir]
        
        return metin
    
    def sutun_sayisisiz_desifrele(self, sifrelenmis_metin):
        sifrelenmis_metin, ekstra_karakterler = self.ortak_nesne.metni_normalize_et(sifrelenmis_metin)
        metin_listesi = []
        
        for sutun_sayisi in range(2, 8):
            for sutun_siralamasi in itertools.permutations(range(sutun_sayisi)):
                tahmin_metin = self.desifrele(sifrelenmis_metin, list(sutun_siralamasi))
                metin_listesi.append((tahmin_metin, list(sutun_siralamasi)))
        
        en_iyi_metin, en_iyi_siralama = self.columnar_turkce_metni_bul(metin_listesi, ekstra_karakterler)
        
        return (en_iyi_metin, en_iyi_siralama)
    
      
    def sutun_sirasi(self, anahtar_kelime):
        anahtar_kelime, _ = self.ortak_nesne.metni_normalize_et(anahtar_kelime)
        alfabe_anahtar_index_cift_liste = []
        sirali_anahtar_index_liste = []
        
        for konum in range(len(anahtar_kelime)):
            alfabe_anahtar_index_cift_liste.append((ALFABE.index(anahtar_kelime[konum]), konum))
        
        alfabe_anahtar_index_cift_liste = sorted(alfabe_anahtar_index_cift_liste)
        
        for _, anahtar_index in alfabe_anahtar_index_cift_liste:
            sirali_anahtar_index_liste.append(anahtar_index)
        
        return sirali_anahtar_index_liste
    
    def sutun_uzunluklari(self, metin_uzunlugu, sutun_sayisi):
        sutundaki_harf_sayisi = metin_uzunlugu // sutun_sayisi
        sutunlarin_uzunluk_listesi = []
        toplam_eklenen_harf_sayisi = 0
        
        for _ in range(sutun_sayisi):
            sutunlarin_uzunluk_listesi.append(sutundaki_harf_sayisi)
            toplam_eklenen_harf_sayisi += sutundaki_harf_sayisi
            
        eklenmeyen_harf_sayisi = metin_uzunlugu - toplam_eklenen_harf_sayisi
        
        if eklenmeyen_harf_sayisi >= 1:
            for index in range(len(sutunlarin_uzunluk_listesi)):
                sutunlarin_uzunluk_listesi[index] += 1
                eklenmeyen_harf_sayisi -= 1
                
                if eklenmeyen_harf_sayisi < 1:
                    break
        
        return sutunlarin_uzunluk_listesi
    
    def columnar_turkce_metni_bul(self, ziplenmis_metinler, ekstra_karakterler):
        metinler = []
        en_iyi_metin = ""
        for metin, sutun_siralamasi in ziplenmis_metinler:
            metin = self.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(metin, ekstra_karakterler)
            metinler.append(metin)
            
        metin, _ = self.ortak_nesne.turkce_metni_bul(metinler)
        en_iyi_metin = metin
            
        kontrol_metin, _ = self.ortak_nesne.metni_normalize_et(metin)
            
        for metin, sutun_siralamasi in ziplenmis_metinler:
            if kontrol_metin == metin:
                return (en_iyi_metin, sutun_siralamasi)

        return "Uygun metin bulunmadı", "Uygun sutun sıralaması bulunamadı"


if __name__ == "__main__": 
    columnar_nesne = columnar()

    yeni_metin = ("Bir zamanlar küçük bir kasabanın kenarında yaşayan genç bir adam vardı. Her sabah erkenden uyanır, penceresinden görünen dağları izler ve hayatının bir gün değişeceğine inanırdı. Kasabada herkes birbirini tanır, günler birbirine benzeyen bir düzen içinde geçerdi. Ancak genç adamın içinde, kimsenin bilmediği büyük bir merak ve keşfetme arzusu vardı. Bir gün evinin tavan arasında eski bir sandık buldu. Sandığın içinde sararmış haritalar, birkaç mektup ve üzerinde garip semboller bulunan küçük bir defter duruyordu. Defteri açtığında ilk sayfada yalnızca şu cümle yazıyordu: Aradığın şey, cesaret edemediğin yolun sonunda seni bekliyor. Bu sözler onun zihninden çıkmıyor,geceleri uyumasına bile engel oluyordu. Birkaç gün boyunca defterin içindeki sembolleri inceleyerek ne anlama geldiklerini çözmeye çalıştı. Sonunda haritalardan birinin kasabanın kuzeyindeki terk edilmiş ormanı gösterdiğini fark etti. Ertesi sabah çantasına biraz yiyecek, su ve defteri koyarak yola çıktı. Ormana girdiğinde ağaçlar o kadar sıkydı ki güneş ışığı bile yere ulaşmakta zorlanıyordu. Bir süre ilerledikten sonra haritada işaretlenmiş eski bir taş köprüye ulaştı. Köprününaltından akan suyun sesi, ormanın sessizliğini bozuyordu. Köprünün diğer tarafında küçük bir patika bulunuyordu ve patikanın sonunda kayaların arasına gizlenmiş bir kapı vardı. Kapının üzerinde defterde gördüğü sembollerin aynısı işlenmişti. Kapıyı iterek açtığında karşısında karanlık bir tünel belirdi. İçeri girmekten korkmasına rağmen merakına yenik düşerek adım attı.Tünelin duvarlarında eski insanların yaşadığına dair çizimler ve yazılar vardı. Derinlere ilerledikçe hava soğuyor ve sessizlik daha da ağırlaşıyordu. Bir noktada tünel genişleyerek büyük bir yeraltı odasına açıldı. Odanın ortasında taş bir masa ve masanın üzerinde parlayan küçük bir küre bulunuyordu. Küreye dokunduğu anda odanın duvarları ışıkla doldu ve geçmişten görüntüler belirmeye başladı. Görüntülerde kasabanın çok eski zamanlarda büyük bir şehir olduğu ve insanların gelişmiş bir uygarlık kurduğu görülüyordu. Ancak bilinmeyen bir felaket nedeniyle şehir terk edilmiş ve insanlar farklı yerlere dağılmıştı. Genç adam, bulduğu defterin bu uygarlığın son bilgilerini taşıdığını anladı. Küre aniden karardı ve odanın içinde derin bir ses yankılandı. Ses, uygarlığın yeniden doğabilmesi için bilgilerin dünyaya ulaştırılması gerektiğini söylüyordu. Genç adam küreyi alarak tünelden geri döndü ve gün batımına doğru kasabaya ulaştı. Ertesi gün yaşlı öğretmenine bulduklarını anlattı ve defteri gösterdi. Öğretmeni sembolleri görünce şaşkınlıkla ayağa kalktı çünkü bu işaretleri yıllardır araştırıyordu. Birlikte defterdeki bilgileri çözmeye başladılar ve kısa sürede kasabanın geçmişi hakkında birçok gerçeği ortaya çıkardılar. Haber yayıldıkça kasabaya farklı şehirlerden araştırmacılar gelmeye başladı. Genç adam artık sıradan hayatına dönmeyeceğini biliyordu. Ancak keşfettiği şeyin yalnızca geçmişe ait olmadığını, geleceği de değiştirebileceğini düşünüyordu. Yıllar sonra kasaba büyük bir araştırma merkezine dönüştü ve dünyanın dört bir yanından insanlar buraya gelmeye başladı. Genç adam ise bütün bu gelişmelerin ortasında hâlâ ilk günkü merakını koruyordu. Çünkü onun için en büyük ödül, bulduğu hazineler değil, bilinmeyene doğru atılan ilk adımın heyecanıydı.")

    #yeni_metin_V2 = ("Bir zamanlar küçük bir kasabanın kenarında yaşayan genç bir adam vardı. Her sabah erkenden uyanır")
    sutun_siralamasi = columnar_nesne.sutun_sirasi("YEDİNCİ")
    
    sifrelenmis_metin, ekstra_karakterler = columnar_nesne.sifrele(yeni_metin, sutun_siralamasi)
    sifrelenmis_metin = columnar_nesne.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(sifrelenmis_metin, ekstra_karakterler)
    print(sifrelenmis_metin)
    
    print(" ")
    print("****************")
    print(" ")
    tekli_desifreleme_sifrelenmis_metin, ekstra_karakterler = columnar_nesne.ortak_nesne.metni_normalize_et(sifrelenmis_metin)
    metin = columnar_nesne.desifrele(tekli_desifreleme_sifrelenmis_metin, sutun_siralamasi)
    metin = columnar_nesne.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(metin, ekstra_karakterler)
    print(metin)

    print("****************")
    print(" ")
    sutun_sayisisiz_desifrele_sifrelenmis_metin = sifrelenmis_metin
    sutun_sayisiz_desifrele = columnar_nesne.sutun_sayisisiz_desifrele(sutun_sayisisiz_desifrele_sifrelenmis_metin)
    print(sutun_sayisiz_desifrele)