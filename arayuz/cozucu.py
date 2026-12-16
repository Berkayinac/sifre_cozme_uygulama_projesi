import sys
from pathlib import Path
import tkinter as tk

sys.path.append(str(Path(__file__).resolve().parent.parent / "sifrelemeler"))
import sifre_cozucu

def sifreyi_coz():
    sifrelenmis_metin = input_text.get("1.0", "end-1c")

    sifre_cozucu_nesne = sifre_cozucu.sifre_cozucu()
    
    en_iyi_metin, en_iyi_anahtar, en_iyi_sifre_cozucu = sifre_cozucu_nesne.coz(sifrelenmis_metin)

    output1.config(state="normal")
    output1.delete("1.0","end")
    output1.insert("1.0", en_iyi_metin)
    output1.config(state="disabled")
    
    output2.config(text=f"Anahtar:  {en_iyi_anahtar}")
    output3.config(text=f"Şifre Çözücü:  {en_iyi_sifre_cozucu}")

if __name__ == "__main__":
    window = tk.Tk()
    window.title("Şifre Çözücü")
    window.geometry("800x300")

    tk.Label(window, text="Şifrelenmiş metni giriniz").pack()

    input_text = tk.Text(window, height=5)
    input_text.pack(fill="x", padx=10)

    tk.Button(window, text="Şifreyi Çöz", command=sifreyi_coz).pack(pady=10)


    metin_cercevesi = tk.Frame(window)
    metin_cercevesi.pack(fill="x", padx=10)

    tk.Label(metin_cercevesi, text="Metin:").pack(side="left",anchor="n")
    output1 = tk.Text(metin_cercevesi, height=5, wrap="word", state="disabled")
    output1.pack(side="left", fill="x", expand=True)

    output2 = tk.Label(window, anchor="w")
    output2.pack(fill="x", padx=10)

    output3 = tk.Label(window, anchor="w")
    output3.pack(fill="x", padx=10)

    window.mainloop()