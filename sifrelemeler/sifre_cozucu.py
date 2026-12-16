from affine import affine
from atbash import atbash
from caesar import caesar
from columnar import columnar
from playfair import playfair
from rail_fence import rail_fence
from substitution import substitution
from vigenere import vigenere
from ortak_fonksiyonlar import ortak_fonksiyonlar

from concurrent.futures import ProcessPoolExecutor, as_completed

import time

class sifre_cozucu:
    
    def __init__(self):
        self.affine_nesne = affine()
        self.atbash_nesne = atbash()
        self.caesar_nesne = caesar()
        self.columnar_nesne = columnar()
        self.playfair_nesne = playfair()
        self.rail_fence_nesne = rail_fence()
        self.substitution_nesne = substitution()
        self.vigenere_nesne = vigenere()
        self.ortak_fonksiyonlar = ortak_fonksiyonlar()
    
    def vigenere_coz(self, sifrelenmis_metin):
        vigenere_metin, vigenere_anahtar_kelime = self.vigenere_nesne.kaba_kuvvet_desifrele(sifrelenmis_metin)
        if vigenere_metin != "Uygun metin bulunmadı":
            return [vigenere_metin, vigenere_anahtar_kelime]
        else:
            return None

    def substitution_coz(self, sifrelenmis_metin):
        substitution_metin, substitution_anahtar = self.substitution_nesne.coz(sifrelenmis_metin)
        if substitution_metin != "Yeterli harf eşleştirilmesi sağlanamadı" and substitution_metin != "Uygun metin bulunmadı":
            return [substitution_metin, substitution_anahtar]
        else:
            return None

    def rail_fence_coz(self, sifrelenmis_metin):
        rail_fence_metin, rail_fence_ray_sayisi = self.rail_fence_nesne.ray_sayisi_olmadan_desifrele(sifrelenmis_metin)
        if rail_fence_metin != "Uygun metin bulunmadı":
            return [rail_fence_metin, rail_fence_ray_sayisi]
        else:
            return None

    def playfair_coz(self, sifrelenmis_metin):
        playfair_metin, playfair_anahtar_kelime = self.playfair_nesne.anahtarsiz_desifrele(sifrelenmis_metin)
        if playfair_metin != "Uygun metin bulunmadı" and playfair_metin != "Metindeki toplam harf sayısı tek olduğu için playfair için uygun değil":
            return [playfair_metin, playfair_anahtar_kelime]
        else:
            return None

    def columnar_coz(self, sifrelenmis_metin):
        columnar_metin, columnar_siralama = self.columnar_nesne.sutun_sayisisiz_desifrele(sifrelenmis_metin)
        if columnar_metin != "Uygun metin bulunmadı":
            return [columnar_metin, columnar_siralama]
        else:
            return None

    def caesar_coz(self, sifrelenmis_metin):
        caesar_metin, caesar_anahtar = self.caesar_nesne.kaba_kuvvet_desifreleme(sifrelenmis_metin)
        if caesar_metin != "Uygun metin bulunmadı":
            return [caesar_metin, caesar_anahtar]
        else:
            return None

    def atbash_coz(self, sifrelenmis_metin):
        atbash_metin, atbash_ekstra_karakterler = self.atbash_nesne.desifrele(sifrelenmis_metin)
        atbash_metin = self.ortak_fonksiyonlar.metindeki_eksik_karakterleri_yeniden_koy(atbash_metin, atbash_ekstra_karakterler)
        return [atbash_metin, "atbash_anahtar"]

    def affine_coz(self, sifrelenmis_metin):
        affine_metin, affine_carpan_eklenen_zip = self.affine_nesne.kaba_kuvvet_desifreleme(sifrelenmis_metin)
        if affine_metin != "Uygun metin bulunmadı":
            return [affine_metin, affine_carpan_eklenen_zip]
        else:
            return None
        
    sifre_cozuculer = {
        "Affine": affine_coz, "Atbash": atbash_coz, "Caesar": caesar_coz,
        "Columnar": columnar_coz, "Playfair": playfair_coz, "RailFence": rail_fence_coz,
        "Substitution": substitution_coz, "Vigenere": vigenere_coz
    }
        
    def coz(self, sifrelenmis_metin):
        
        sozluk = {}
        
        with ProcessPoolExecutor() as executor:
            sifre_cozum_sonuclari = {}
            for sifre_cozucu, cozucu_metodu in self.sifre_cozuculer.items():
                calisan_metot = executor.submit(cozucu_metodu, self, sifrelenmis_metin)
                sifre_cozum_sonuclari[calisan_metot] = sifre_cozucu
                
            for calisan_metot in as_completed(sifre_cozum_sonuclari):
                sifre_cozucu = sifre_cozum_sonuclari[calisan_metot]
                
                sonuc = calisan_metot.result()
                
                if sonuc is not None:
                    sozluk[sifre_cozucu] = sonuc
        
        en_iyi_metin, en_iyi_anahtar, en_iyi_sifre_cozucu = self.ortak_fonksiyonlar.sifre_cozucu_turkce_metni_bul(sozluk)

        return en_iyi_metin, en_iyi_anahtar, en_iyi_sifre_cozucu
    
    
if __name__ == "__main__":
    baslangic = time.perf_counter()
    sifre_cozucu_nesne = sifre_cozucu()

    affine_yeni_metin = "FZK PYCYITYK MUŞUM FZK MYSYFYIRI MHIYKRIBY İYAYİYI ÜHIŞ FZK YBYC ÇYKBR. JHK SYFYJ HKMHIBHI NİYIRK, EHILHKHSZIBHI ÜVKUIHI BYDTYKR ZPTHK ÇH JYİYĞRIRI FZK ÜUI BHDZAHLHDZIH ZIYIRKBR. MYSYFYBY JHKMHS FZKFZKZIZ ĞYIRK, ÜUITHK FZKFZKZIH FHIPHİHI FZK BUPHI ZŞZIBH ÜHŞHKBZ. YILYM ÜHIŞ YBYCRI ZŞZIBH, MZCSHIZI FZTCHBZDZ FUİUM FZK CHKYM ÇH MHAOHĞCH YKPNSN ÇYKBR. FZK ÜUI HÇZIZI ĞYÇYI YKYSRIBY HSMZ FZK SYIBRM FNTBN. SYIBRDRI ZŞZIBH SYKYKCRA JYKZĞYTYK, FZKMYŞ CHMĞNE ÇH UPHKZIBH ÜYKZE SHCFÖTTHK FNTNIYI MUŞUM FZK BHOĞHK BNKNİÖKBN. BHOĞHKZ YŞĞRDRIBY ZTM SYİOYBY İYTIRPLY AN LUCTH İYPRİÖKBN: YKYBRDRI AHİ, LHSYKHĞ HBHCHBZDZI İÖTNI SÖINIBY SHIZ FHMTZİÖK. FN SVPTHK ÖINI PZJIZIBHI ŞRMCRİÖK,ÜHLHTHKZ NİNCYSRIY FZTH HIÜHT ÖTNİÖKBN. FZKMYŞ ÜUI FÖİNILY BHOĞHKZI ZŞZIBHMZ SHCFÖTTHKZ ZILHTHİHKHM IH YITYCY ÜHTBZMTHKZIZ ŞVPCHİH ŞYTRAĞR. SÖINIBY JYKZĞYTYKBYI FZKZIZI MYSYFYIRI MNPHİZIBHMZ ĞHKM HBZTCZA ÖKCYIR ÜVSĞHKBZDZIZ OYKM HĞĞZ. HKĞHSZ SYFYJ ŞYIĞYSRIY FZKYP İZİHLHM, SN ÇH BHOĞHKZ MÖİYKYM İÖTY ŞRMĞR. ÖKCYIY ÜZKBZDZIBH YDYŞTYK Ö MYBYK SRMİBR MZ ÜUIHA RARDR FZTH İHKH NTYACYMĞY PÖKTYIRİÖKBN. FZK SUKH ZTHKTHBZMĞHI SÖIKY JYKZĞYBY ZAYKHĞTHICZA HSMZ FZK ĞYA MVEKUİH NTYAĞR. MVEKUIUIYTĞRIBYI YMYI SNİNI SHSZ, ÖKCYIRI SHSSZPTZDZIZ FÖPNİÖKBN. MVEKUIUI BZDHK ĞYKYORIBY MUŞUM FZK EYĞZMY FNTNINİÖKBN ÇH EYĞZMYIRI SÖINIBY MYİYTYKRI YKYSRIY ÜZPTHICZA FZK MYER ÇYKBR. MYERIRI UPHKZIBH BHOĞHKBH ÜVKBUDU SHCFÖTTHKZI YİIRSR ZATHICZAĞZ. MYERİR ZĞHKHM YŞĞRDRIBY MYKARSRIBY MYKYITRM FZK ĞUIHT FHTZKBZ. ZŞHKZ ÜZKCHMĞHI MÖKMCYSRIY KYDCHI CHKYMRIY İHIZM BUAHKHM YBRC YĞĞR.ĞUIHTZI BNÇYKTYKRIBY HSMZ ZISYITYKRI İYAYBRDRIY BYZK ŞZPZCTHK ÇH İYPRTYK ÇYKBR. BHKZITHKH ZTHKTHBZMŞH JYÇY SÖDNİÖK ÇH SHSSZPTZM BYJY BY YDRKTYARİÖKBN. FZK IÖMĞYBY ĞUIHT ÜHIZATHİHKHM FUİUM FZK İHKYTĞR ÖBYSRIY YŞRTBR. ÖBYIRI ÖKĞYSRIBY ĞYA FZK CYSY ÇH CYSYIRI UPHKZIBH EYKTYİYI MUŞUM FZK MUKH FNTNINİÖKBN. MUKHİH BÖMNIBNDN YIBY ÖBYIRI BNÇYKTYKR RARMTY BÖTBN ÇH ÜHŞCZAĞHI ÜVKUIĞUTHK FHTZKCHİH FYATYBR. ÜVKUIĞUTHKBH MYSYFYIRI ŞÖM HSMZ PYCYITYKBY FUİUM FZK AHJZK ÖTBNDN ÇH ZISYITYKRI ÜHTZACZA FZK NİÜYKTRM MNKBNDN ÜVKUTUİÖKBN. YILYM FZTZICHİHI FZK OHTYMHĞ IHBHIZİTH AHJZK ĞHKM HBZTCZA ÇH ZISYITYK OYKMTR İHKTHKH BYDRTCRAĞR. ÜHIŞ YBYC, FNTBNDN BHOĞHKZI FN NİÜYKTRDRI SÖI FZTÜZTHKZIZ ĞYARBRDRIR YITYBR. MUKH YIZBHI MYKYKBR ÇH ÖBYIRI ZŞZIBH BHKZI FZK SHS İYIMRTYIBR. SHS, NİÜYKTRDRI İHIZBHI BÖDYFZTCHSZ ZŞZI FZTÜZTHKZI BUIİYİY NTYAĞRKRTCYSR ÜHKHMĞZDZIZ SVİTUİÖKBN. ÜHIŞ YBYC MUKHİZ YTYKYM ĞUIHTBHI ÜHKZ BVIBU ÇH ÜUI FYĞRCRIY BÖDKN MYSYFYİY NTYAĞR. HKĞHSZ ÜUI İYATR VDKHĞCHIZIH FNTBNMTYKRIR YITYĞĞR ÇH BHOĞHKZ ÜVSĞHKBZ. VDKHĞCHIZ SHCFÖTTHKZ ÜVKUILH AYAMRITRMTY YİYDY MYTMĞR ŞUIMU FN ZAYKHĞTHKZ İRTTYKBRK YKYAĞRKRİÖKBN. FZKTZMĞH BHOĞHKBHMZ FZTÜZTHKZ ŞVPCHİH FYATYBRTYK ÇH MRSY SUKHBH MYSYFYIRI ÜHŞCZAZ JYMMRIBY FZKŞÖM ÜHKŞHDZ ÖKĞYİY ŞRMYKBRTYK. JYFHK İYİRTBRMŞY MYSYFYİY OYKMTR AHJZKTHKBHI YKYAĞRKCYLRTYK ÜHTCHİH FYATYBR. ÜHIŞ YBYC YKĞRM SRKYBYI JYİYĞRIY BVICHİHLHDZIZ FZTZİÖKBN. YILYM MHAOHĞĞZDZ AHİZI İYTIRPLY ÜHŞCZAH YZĞ ÖTCYBRDRIR, ÜHTHLHDZ BH BHDZAĞZKHFZTHLHDZIZ BUAUIUİÖKBN. İRTTYK SÖIKY MYSYFY FUİUM FZK YKYAĞRKCY CHKMHPZIH BVIUAĞU ÇH BUIİYIRI BVKĞ FZK İYIRIBYI ZISYITYK FNKYİY ÜHTCHİH FYATYBR. ÜHIŞ YBYC ZSH FUĞUI FN ÜHTZACHTHKZI ÖKĞYSRIBY JÂTÂ ZTM ÜUIMU CHKYMRIR MÖKNİÖKBN. ŞUIMU ÖINI ZŞZI HI FUİUM VBUT, FNTBNDN JYPZIHTHK BHDZT, FZTZICHİHIH BÖDKN YĞRTYI ZTM YBRCRI JHİHLYIRİBR."
    playfair_yeni_metin = "AÖC VTİNHİHN OSFŞM AÖN OÇANCNHDC LDHNCGDKB SNSBSNH ĞFAD AÖB NÇNO ÜNBEÇ. ELA VNCNT GHLDDKDH ÜZNHGC, LIHAGHÇUKAEFR DOBŞTDH ÇNEÖNBÇ PUPGH UG TNSBCFCDH COA FVD KFIKSIHFIKAÇ LHNCDNGD. PÇANCNÇN TGHLDY AOAAÖAOAK RNCDG, OŞTULB COAAÖAOHD HĞCŞĞUDH AÖN GVSDH SİKAEF ĞFDFNGS. ÇHANİ ĞFAD NÇTİDC SİKAEF, LKİÜDHKA AÖMOFEÖÇÖ AVZŞM AÖT OGHNİ UG LDÜDFHLF NBSÜŞÜ SRNGĞ. COA FVH DSOAKH RRSNH NBÇADCÇN ÇULK AÖA VNHEÇÖ NHUEŞ. AÇDKÇIDC SİKAEF AÇBNTODZ TNAORNİHB, COAİNF İDLHÜO ZF UUIAODKF ĞNBKİ UÇÖTÖMULB CHUŞHNH MŞFSÖ NOA EFMFGH EŞHVVÖNGŞ. EFGHFAO ÇİCFIÇDKÇ SML AÇÜĞNÇB SHİCDCIN SZ HTÜUL SBCPVÖNGS: HBNEÇIÇD NĞU, HIAÇHGH FEFLFÇKÇÖB ŞÖMŞH VİHŞDKÇ ADHÖ ADLMKVÖB. CÜ ŞPYULG VHŞC ŞLAAKDKDH DÇLOĞZVG,ĞFHIULAO ÜZÜLÇADCN CKMĞ LDHĞF MÖUHVÖNG. YHOAİN DĞŞ TRÖZÜHA NÇFGHFAO AKİSDKDL SAFLRÖMPUL AOKAHIULUĞH GŞ DÇHHKT İRÇLUÇKLMGHK ASİPYLF UĞİÇPEÜ. NÇZKRŞH ÇNTNAORNİHNG NHAÖAOA KDŞÇANCNH DCLŞUISÖDKD LMAG HLDÇKMO KSVGİT CDĞOÜAGHÇKÇÖ AKÇT NOFH. AMGHHF ASAÇC NAENHRNZÇ HNAÖB NSZÖSIH, DL ŞÜ UGEFMFG HKLÖVNB NİVÖ İHDÇM. NGPTON HRÇOAÇKÇÖD KÇHÇBEİ N BÖLNÇ NBZÇÖŞ EÇ LKFVH DZDZD IÇAÖ ULUĞ HGHUNSİTM NCSVGİHCDVÖN. GYH OAŞV HGKMGHULÇKMN DHVİH BNTNBMAN ÇÇSSNHGHMDHO KUDŞ İÖA OAR NNŞPİTV UĞHUNS. CFLPOCŞTŞTHİCFDK NHNİ NHŞÜZ ÜAŞÇ, UKÖTONH DCUÇYİASUPÖÇ KAÖAPVÜZV. GEŞLPOCŞ TŞTÇK IFBRNBTÇD CÇNMŞ FSÖ NOAİCA MİNHYUHHŞVÖ NG ÜYILNRKLN HDCVİHŞ DKNİBSHİN BDCNBÇA DCRÇPSULT KKS AÖNO CİGZN. BEÇİNZP CDTŞUIAO DKFEFGHF NGFĞOBF ŞFYUÇÖTÖMUL AOHNŞB ÇZÇPUKDHOK. ÜNKLCİ ĞZÇPHF HGİNFAÇID CÇNİNNVÇZD CÇNİNBNH KDP AÖBRŞ TLUHĞMK. NGKPS İGHOÇOALF MNDHLÖNOİT ZÇHNBN FÖDHLFBN PDHNU ĞAKŞKVU GHDL NÇFP.NRCFFTH DMKDKÜYNBİHC GDKH ÇŞİKPKAAÇH KNBDCSBSNE ÇIÇH NÇNOAİSS PO MGHUGSB CPİHG. RNBEÇEFAO HKGHÇLULHOF EKLD FTNSRVİ EY VÖGRÇUÇUA SUPK LÇ NTNÇNBÇGCİHZD. VÖN GYHOARK MNNÇN RŞTLUĞFAKUKĞ UGHDL TYZ VÖNOAUĞ BNMHGPÇ NZÇHNÇ. İEPEÇK GNHDCVGRN ZÇD KNR NSAÖ TO ÇARSFLÇ ANHDCVSG HKAEFİCH OBSNH MŞF SÖNO AMŞHGHYUHHŞ. VÖNGŞL VTĞUFEÖLŞ HEŞE YNHÇNK GNHDCEŞSR HONBĞP DZDPİ HG KKEÜYFĞFD OKÜNDHĞOTV HRUMGHHĞM KTOĞUĞH. NSİHEÇĞOTVHR UMGHEFİNA ÇCN CDAD ÖLÇULKSCİT HKNBÇ NTY ZVÖNO AUDALG VK EYEÜYÇLAŞN HİHCGRDL UKS OKYNOAÜZ ÇRHODPL ŞNGYEVEOBUM. VZVGE ŞNHANÖNKMK ALF UĞHCOAG FİHLDRHFE DHÖSU LUDA LBRGHLD ÇK MOKSUGKA AÇHKNB ÇTNOPEU ĞHOGHFEBÇE. PPFÜ NÇĞD, HİÇÇNÖT HUEŞEYEF MF GHKAHYÜZÇR HOÇ IDCVİHCKMÇO ULAOAKRNZD EÇIÇCD. NHİH EÇMŞHG NHKÇDHİ NB NNGGZG LÇNCDA KİSDK FEG HKA AÖAVÇUSBDŞ. EPN, HEÇUÇŞÜVĞN BPEIÇBŞ DHKÇDHGKÇBA ÖMOÇ UKPSİKAAÖO EKMGHKA FŞBŞBSHSİHÜNG CEPİTZÇĞFHG MNÖÇKASAYB. MUVÖ NGVE DHİÇÇN OLVTĞU SÇİHBNMN ŞTLU EFRDG HK ÇKB FŞUGFVHC NRFPD CNÇÖGHVİ NAÇCNS. BHUNSC FGH HFASF VBŞNSPEYÖHG FÜDHKAĞHHUEŞ LMNBDCÇ CH KNRCFUG EFMFGHOÇ. İYHFNGKPG BFHLFAKUÇÖ TÖMULAO ĞOTVHADUNSP DHKDP İHBSBÇ NİHİM NÇ DŞTMŞHYKSN BFHULAOZĞ MPİHNGGCNBNSC. FCGVÖNGY HOAMKMNFEF GHFNGDLÖA KMÇOULA OĞİÜPĞUĞHN Sİ HEÇİ HGRDLÇ ZÇAVTFEDL ÇANCNHD CĞFFİKSL ANİPDD KNCOAGİ ODGHDF ÇÖVGRNSBDÇ. İNNGE PNBTNHĞBVB SEPEÇİDN İÇANCB STÇNBLMDZLE OAULNGDHNBNSCF TONAEPN BĞFMOĞU. ĞHNS İHEÇ ĞFADN ÇTİNBCF İŞGCNÇNH TNSBCFHNĞKTKĞ UIHFIKAÖA. KMÖSV GEŞNHANLPL DÜDFH AMÇÖUDSÖ BŞHİCDC IRÇ FDOKUDÇSRM, MONÇÇIDC ÇĞ LUIHFIKÇFEFIKSAMHGA ÖULHIÇÖAKFŞ. UVTŞVÖ NGÜZE PİHAVK RBNİN AÇC NTYZVÖNOA NBNSCFTOT İGHLDSP HD ĞKTŞÜNVY FEŞT SBC DDKOBRCO ASBCDDKN HKAAÇH KNBHYBN SBĞFMOĞ. UĞHN SİHE ÇĞF ADNÇT İS AĞHTFŞTHYĞFM KÜKLUGHKA VÂGÂ RNZ ÇDKNT MKMLFVDŞ TÜGHNİDCD. PVGÜZ VGEŞ FSDŞ VM HŞAKİ SHDH, CVZŞMKĞ UMHYKEYEH ECSKA, LUGHEFÇÖÖHK MKALF UĞHDGK GBS HCFİHA KMLNÇFPDCEL.UĞANCDŞĞĞP"

    print(sifre_cozucu_nesne.coz(affine_yeni_metin))


    bitis = time.perf_counter()

    print(f"Çalışma süresi: {bitis - baslangic:.6f} saniye")