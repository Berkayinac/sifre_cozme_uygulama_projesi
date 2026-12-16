from sabitler import ALFABE
import ortak_fonksiyonlar as ortak

class atbash:
    def __init__(self):
        self.ortak_nesne = ortak.ortak_fonksiyonlar()
    
    def sifrele(self, metin):
        metin, ekstra_karakterler = self.ortak_nesne.metni_normalize_et(metin)
        son_metin = ""
        
        for harf in metin:
            harf_index = ALFABE.index(harf)
            son_harf = ( len(ALFABE) - 1 ) - harf_index
            son_metin += ALFABE[son_harf]

        return son_metin, ekstra_karakterler
    
    def desifrele(self, cozulecek_metin):
        return self.sifrele(cozulecek_metin)


if __name__ == "__main__": 
    atbash_nesne = atbash()

    sifrele_atbash, sifrele_ekstra_karakterler = atbash_nesne.sifrele("Bir zamanlar küçük bir kasabanın kenarında yaşayan genç bir adam vardı.")
    sifrele_atbash = atbash_nesne.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(sifrele_atbash, sifrele_ekstra_karakterler)
    print("sifrele_atbash: ", sifrele_atbash, "karakterler:", sifrele_ekstra_karakterler)
    print("---------------------")

    desifrele_atbash, desifrele_ekstra_karakterler = atbash_nesne.desifrele(sifrele_atbash)
    desifrele_atbash = atbash_nesne.ortak_nesne.metindeki_eksik_karakterleri_yeniden_koy(desifrele_atbash, desifrele_ekstra_karakterler)
    print("desifrele_atbash: ", desifrele_atbash, "karakterler:", desifrele_ekstra_karakterler)
