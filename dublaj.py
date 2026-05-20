import customtkinter as ct
import random
from PIL import Image

def incepe_dublaj(app_parent, sold_curent, ultimul_castig, callback_finalizare):
    # Fereastra de dublaj
    meniu = ct.CTkToplevel(app_parent)
    meniu.title("Gamble - Dublaj")
    latime = 800
    inaltime = 600
    screen_width = meniu.winfo_screenwidth()
    screen_height = meniu.winfo_screenheight()
    x = int((screen_width / 2) - (latime / 2))
    y = int((screen_height / 2) - (inaltime / 2))
    meniu.geometry(f"{latime}x{inaltime}+{x}+{y}")
    meniu.configure(fg_color="#1a0b00") 
    meniu.attributes("-topmost", True)
    meniu.resizable(False, False)

    sold_baza = sold_curent - ultimul_castig
    stare = {
        "castig_curent": ultimul_castig,
        "pas": 1,
        "evaluat": False,
        "animatie_activa": True
    }

    # ================= ÎNCĂRCARE IMAGINI =================
    try:
        img_stare1 = ct.CTkImage(light_image=Image.open("imagini/stare_1.png"), 
                                 dark_image=Image.open("imagini/stare_1.png"), size=(140, 200))
        img_stare2 = ct.CTkImage(light_image=Image.open("imagini/stare_2.png"), 
                                 dark_image=Image.open("imagini/stare_2.png"), size=(140, 200))
    except FileNotFoundError:
        print("Eroare: Lipsesc imaginile stare_1.png sau stare_2.png din folderul 'imagini'.")
        img_stare1, img_stare2 = None, None

    # ================= HEADER =================
    header_frame = ct.CTkFrame(meniu, fg_color="transparent")
    header_frame.pack(pady=(30, 5), fill="x", padx=50)
    ct.CTkLabel(header_frame, text="Miza Gamble", font=("Arial", 20, "bold"), text_color="white").pack(side="left")
    ct.CTkLabel(header_frame, text="Câștigați cu Gamble", font=("Arial", 20, "bold"), text_color="white").pack(side="right")

    val_frame = ct.CTkFrame(meniu, fg_color="transparent")
    val_frame.pack(fill="x", padx=70)
    lbl_miza = ct.CTkLabel(val_frame, text=f"{stare['castig_curent']:.2f}", font=("Arial Black", 26), text_color="#d4af37")
    lbl_miza.pack(side="left")
    lbl_castig_pot = ct.CTkLabel(val_frame, text=f"{stare['castig_curent']*2:.2f}", font=("Arial Black", 26), text_color="#d4af37")
    lbl_castig_pot.pack(side="right")

    # ================= MIDDLE =================
    mid_frame = ct.CTkFrame(meniu, fg_color="transparent")
    mid_frame.pack(pady=40, expand=True)

    def schimba_poza_idle():
        """Animația continuă a cărții (loop)"""
        if stare["animatie_activa"] and not stare["evaluat"] and img_stare1 and img_stare2:
            poza_curenta = carte_mijloc.cget("image")
            poza_urmatoare = img_stare2 if poza_curenta == img_stare1 else img_stare1
            carte_mijloc.configure(image=poza_urmatoare)
            meniu.after(250, schimba_poza_idle) 

    def inchide_si_salveaza():
        sold_final = sold_baza + stare["castig_curent"]
        callback_finalizare(sold_final)
        meniu.destroy()

    def evalueaza_rezultat(alegere):
        if stare["evaluat"]: return
        
        # Oprim animația imediat
        stare["animatie_activa"] = False
        stare["evaluat"] = True
        btn_incaseaza.configure(state="disabled")

        # ==========================================
        # MATEMATICA NOUĂ PROGRESIVĂ
        # ==========================================
        pas = stare["pas"]
        if pas == 1:
            sansa_castig = random.randint(1, 2) # Pas 1: Șansă 1/2 (50%)
        elif pas == 2:
            sansa_castig = random.randint(1, 3) # Pas 2: Șansă 1/3 (33%)
        else:
            sansa_castig = random.randint(1, 4) # Pas 3: Șansă 1/4 (25%)

        if alegere == sansa_castig:
            # Castig
            carte_mijloc.configure(image=None, fg_color="#cc0000" if alegere == 1 else "#000000")
            stare["castig_curent"] *= 2
            stare["pas"] += 1

            if stare["pas"] > 3:
                lbl_info.configure(text="DUBLAJ MAXIM!", text_color="#39ff14")
                lbl_miza.configure(text=f"{stare['castig_curent']:.2f}")
                lbl_castig_pot.configure(text="-")
                meniu.after(2000, inchide_si_salveaza) 
            else:
                lbl_info.configure(text=f"CORECT! PASUL {stare['pas']}/3", text_color="#39ff14")
                lbl_miza.configure(text=f"{stare['castig_curent']:.2f}")
                lbl_castig_pot.configure(text=f"{stare['castig_curent']*2:.2f}")
                
                # Permitem continuarea după o mică pauză
                btn_incaseaza.configure(state="normal")
                def reluare():
                    stare["evaluat"] = False
                    stare["animatie_activa"] = True
                    carte_mijloc.configure(fg_color="transparent", image=img_stare1)
                    schimba_poza_idle()
                meniu.after(1000, reluare)
        else:
            # Pierdere
            if sansa_castig == 1: carte_mijloc.configure(image=None, fg_color="#cc0000") 
            elif sansa_castig == 2: carte_mijloc.configure(image=None, fg_color="#000000") 
            else: carte_mijloc.configure(image=None, fg_color="#555555") 
            
            stare["castig_curent"] = 0
            lbl_info.configure(text="AI PIERDUT!", text_color="red")
            meniu.after(1500, inchide_si_salveaza)

    # Butoane
    ct.CTkButton(mid_frame, text="ROȘU", width=160, height=90, font=("Arial Black", 22), 
                 fg_color="#cc0000", hover_color="#ff4444", corner_radius=50, 
                 command=lambda: evalueaza_rezultat(1)).pack(side="left", padx=30)

    carte_mijloc = ct.CTkLabel(mid_frame, text="", image=img_stare1, width=140, height=200, fg_color="transparent")
    carte_mijloc.pack(side="left", padx=10)

    ct.CTkButton(mid_frame, text="NEGRU", width=160, height=90, font=("Arial Black", 22), 
                 fg_color="#000000", hover_color="#333333", border_width=3, border_color="#555555", 
                 corner_radius=50, command=lambda: evalueaza_rezultat(2)).pack(side="left", padx=30)

    # Info & Cash Out
    lbl_info = ct.CTkLabel(meniu, text="Selectați „Roșu” sau „Negru”!", font=("Arial", 16), text_color="white")
    lbl_info.pack(pady=10)

    btn_incaseaza = ct.CTkButton(meniu, text="ÎNCASEAZĂ", width=220, height=50, font=("Arial Black", 16), 
                                 fg_color="#0a2a0a", text_color="#39ff14", border_width=2, 
                                 border_color="#39ff14", command=inchide_si_salveaza)
    btn_incaseaza.pack(pady=(10, 20))

    # Pornim animația loop la deschidere
    schimba_poza_idle()