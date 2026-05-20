import customtkinter as ct
from PIL import Image, ImageTk
import random
import os
import sanse_si_linii as sl 
import dublaj
import speciala
import audio
import traceback 
sold_curent = 500.00
valori_miza = [
    0.10, 0.15, 0.20, 0.25, 0.50, 1.00,
    1.50, 2.00, 2.50, 3.00, 3.50, 4.00, 
    4.50, 5.00, 5.50, 6.00, 6.50, 7.00, 7.50,
    10.00, 15.00, 20.00, 25.00, 50.00, 75.00, 100
]
index_miza = 5 
miza_curenta = valori_miza[index_miza]

celule_simboluri = [[None for _ in range(5)] for _ in range(3)]
dictionar_imagini = {} 
se_invarte = False
pierderi_consecutive = 0
ultimul_castig = 0
clipeste_gamble = False 
asteapta_incasare = False

# --- VARIABILE PENTRU SPECIALĂ ---
in_speciala = False
rotiri_ramase = 0
simbol_special = None
castig_speciala = 0

cale_background = "imagini/desert.png" 

BG_COLOR = "#0a0500"
REEL_BG = "#000000"   
GOLD = "#d4af37"      
PANEL_BG = "#111111"  
GREEN_TEXT = "#39ff14" 
RED_GAMBLE = "#cc0000"
PURPLE_SPEC = "#660066"
CYAN_TEXT = "#00ffff" 

# ==========================================
# FUNCȚIE NOUĂ: CENTRARE POP-UP-URI
# ==========================================

def centreaza_fereastra(fereastra, latime, inaltime):
    """Calculează centrul ecranului și plasează fereastra acolo"""
    screen_width = fereastra.winfo_screenwidth()
    screen_height = fereastra.winfo_screenheight()
    x = int((screen_width / 2) - (latime / 2))
    y = int((screen_height / 2) - (inaltime / 2))
    fereastra.geometry(f"{latime}x{inaltime}+{x}+{y}")

def animatie_buton_gamble():
    global clipeste_gamble
    if clipeste_gamble:
        culoare_curenta = btn_gamble.cget("fg_color")
        culoare_noua = "#00cc00" if culoare_curenta == RED_GAMBLE else RED_GAMBLE
        btn_gamble.configure(fg_color=culoare_noua)
        app.after(400, animatie_buton_gamble)

def incarca_imagini():
    simboluri_joc = ['a', 'k', 'q', 'j', '10', "exp", "far", "cleo", "gandac", "speciala"]
    for simbol in simboluri_joc:
        cale_imagine = f"imagini/{simbol}.png" 
        if os.path.exists(cale_imagine):
            img = ct.CTkImage(light_image=Image.open(cale_imagine), dark_image=Image.open(cale_imagine), size=(200, 180)) 
            dictionar_imagini[simbol] = img
        else:
            dictionar_imagini[simbol] = None

def update_display():
    lbl_miza_curenta.configure(text=f"{miza_curenta:.2f}")
    lbl_sold.configure(text=f"SOLD: {sold_curent:.2f}")

def action_gamble():
    global sold_curent, ultimul_castig, clipeste_gamble, asteapta_incasare
    clipeste_gamble = False 
    btn_gamble.place_forget() 
    asteapta_incasare = False
    btn_start.configure(text="START", text_color=GREEN_TEXT, border_color=GREEN_TEXT)
    
    def la_finalizare_dublaj(sold_nou_primit):
        global sold_curent
        sold_curent = sold_nou_primit
        update_display()
        if sold_curent > (sold_curent - ultimul_castig): 
            lbl_mesaj.configure(text=f"SOLD ACTUALIZAT!", text_color=GREEN_TEXT)
        else:
            lbl_mesaj.configure(text=f"AI PIERDUT DUBLAJUL!", text_color="red")
            
    dublaj.incepe_dublaj(app, sold_curent, ultimul_castig, la_finalizare_dublaj)

# ==========================================
# LOGICA SPECIALĂ (CUMPĂRARE ȘI RULARE)
# ==========================================
def deschide_meniu_speciala():
    if se_invarte or asteapta_incasare or in_speciala: return 
    
    meniu = ct.CTkToplevel(app)
    meniu.title("Cumpără Speciala")
    centreaza_fereastra(meniu, 450, 350) # <-- Folosim centrarea
    meniu.configure(fg_color="#0a0500") # Fundal închis
    meniu.attributes("-topmost", True)
    meniu.resizable(False, False)
    
    # Chenar interior elegant
    inner_frame = ct.CTkFrame(meniu, fg_color=PANEL_BG, border_width=2, border_color=GOLD, corner_radius=15)
    inner_frame.pack(padx=20, pady=20, fill="both", expand=True)
    
    ct.CTkLabel(inner_frame, text="✨ CUMPĂRĂ SPECIALA ✨", font=("Arial Black", 20), text_color=GOLD).pack(pady=(20, 10))
    
    # Label preț dinamic
    lbl_pret = ct.CTkLabel(inner_frame, text=f"PREȚ: {miza_curenta * 100:.2f} RON", font=("Arial", 24, "bold"), text_color=GREEN_TEXT)
    
    # Funcții locale pentru butoanele de plus/minus din popup
    def update_pret_popup():
        lbl_pret.configure(text=f"PREȚ: {miza_curenta * 100:.2f} RON")
        update_display() # Actualizăm și ecranul principal în spate
        
    def scade_miza_popup():
        global index_miza, miza_curenta
        if index_miza > 0:
            index_miza -= 1
            miza_curenta = valori_miza[index_miza]
            lbl_miza_popup.configure(text=f"{miza_curenta:.2f}")
            update_pret_popup()

    def creste_miza_popup():
        global index_miza, miza_curenta
        if index_miza < len(valori_miza) - 1:
            index_miza += 1
            miza_curenta = valori_miza[index_miza]
            lbl_miza_popup.configure(text=f"{miza_curenta:.2f}")
            update_pret_popup()

    # Selectorul de miză din interiorul popup-ului
    miza_box = ct.CTkFrame(inner_frame, fg_color="transparent")
    miza_box.pack(pady=10)
    ct.CTkLabel(miza_box, text="Schimbă Miza:", font=("Arial", 14), text_color="white").pack()
    
    miza_btns = ct.CTkFrame(miza_box, fg_color="transparent")
    miza_btns.pack()
    ct.CTkButton(miza_btns, text="-", width=35, height=35, font=("Arial Black", 18), fg_color="#333333", command=scade_miza_popup).pack(side="left", padx=5)
    lbl_miza_popup = ct.CTkLabel(miza_btns, text=f"{miza_curenta:.2f}", font=("Arial", 22, "bold"), text_color=GOLD)
    lbl_miza_popup.pack(side="left", padx=15)
    ct.CTkButton(miza_btns, text="+", width=35, height=35, font=("Arial Black", 18), fg_color="#333333", command=creste_miza_popup).pack(side="left", padx=5)

    lbl_pret.pack(pady=(10, 20))
    
    def confirma_cumparare():
        global sold_curent
        pret_speciala = miza_curenta * 100
        if sold_curent >= pret_speciala:
            sold_curent -= pret_speciala
            update_display()
            audio.pune_sunet("win_speciala")
            timp_asteptare = audio.afla_durata("speciala") # <--- AFLĂM CÂT DUREAZĂ SUNETUL
            meniu.destroy()
            app.after(timp_asteptare, declanseaza_speciala)
        else:
            lbl_pret.configure(text="SOLD INSUFICIENT!", text_color="red")

    cadru_butoane = ct.CTkFrame(inner_frame, fg_color="transparent")
    cadru_butoane.pack()
    ct.CTkButton(cadru_butoane, text="RENUNȚĂ", width=120, height=40, font=("Arial Black", 14), fg_color="#333333", hover_color="#555555", command=meniu.destroy).pack(side="left", padx=10)
    ct.CTkButton(cadru_butoane, text="CUMPĂRĂ", width=120, height=40, font=("Arial Black", 14), fg_color="#0a2a0a", text_color=GREEN_TEXT, border_width=2, border_color=GREEN_TEXT, hover_color="#114411", command=confirma_cumparare).pack(side="left", padx=10)

def declanseaza_speciala():
    global in_speciala, rotiri_ramase, simbol_special, castig_speciala, asteapta_incasare
    in_speciala = True
    asteapta_incasare = False
    btn_gamble.place_forget()
    
    simbol_special = speciala.extrage_simbol() 
    rotiri_ramase = 10
    castig_speciala = 0
    
    lbl_mesaj.configure(text="SE EXTRAGE SIMBOLUL...", text_color=GOLD)
    
    extragere = ct.CTkToplevel(app)
    extragere.title("Simbol Magic")
    centreaza_fereastra(extragere, 400, 380) # Centrat și un pic mai înalt
    extragere.configure(fg_color=PANEL_BG)
    extragere.attributes("-topmost", True)
    
    ct.CTkLabel(extragere, text="10 ROTIRI GRATUITE", font=("Arial Black", 24), text_color=GOLD).pack(pady=(20, 10))
    ct.CTkLabel(extragere, text="SIMBOL EXPANDABIL:", font=("Arial", 16), text_color="white").pack()
    
    # Locul unde va rula animația
    lbl_imagine_speciala = ct.CTkLabel(extragere, text="")
    lbl_imagine_speciala.pack(pady=20)
    
    simboluri_animatie = ['a', 'k', 'q', 'j', '10', 'exp', 'far', 'cleo', 'gandac']
    
    # --- FUNCȚIA DE ANIMAȚIE ---
    def ruleaza_animatie(cadre_ramase):
        if cadre_ramase > 0:
            # Alegem un simbol la întâmplare și îl afișăm (efect de derulare)
            simbol_temp = random.choice(simboluri_animatie)
            img_temp = dictionar_imagini.get(simbol_temp)
            if img_temp:
                lbl_imagine_speciala.configure(image=img_temp, text="")
            else:
                lbl_imagine_speciala.configure(image=None, text=simbol_temp.upper(), font=("Arial Black", 50), text_color="white")
            
            # Repetăm la fiecare 100ms
            extragere.after(100, ruleaza_animatie, cadre_ramase - 1)
        else:
            audio.opreste_sunet("spin")
            # ANIMAȚIA S-A TERMINAT -> Afișăm simbolul real câștigător!
            img_final = dictionar_imagini.get(simbol_special)
            if img_final:
                lbl_imagine_speciala.configure(image=img_final, text="")
            else:
                lbl_imagine_speciala.configure(image=None, text=simbol_special.upper(), font=("Arial Black", 60), text_color=GOLD)
            
            lbl_mesaj.configure(text=f"SIMBOL ALES: {simbol_special.upper()}!", text_color=GREEN_TEXT)
            
            # Stăm 2 secunde să vadă ce i-a picat, apoi dăm drumul la rotiri
            extragere.after(2000, start_free_spins)

    def start_free_spins():
        extragere.destroy()
        executa_spin_speciala()
        
    # Declansăm animația (20 de cadre înseamnă 2 secunde de suspans vizual)
    ruleaza_animatie(20)

def executa_spin_speciala():
    global rotiri_ramase
    if rotiri_ramase > 0:
        lbl_mesaj.configure(text=f"FREE SPINS: {rotiri_ramase}/10 | TOTAL: {castig_speciala:.2f}", text_color=CYAN_TEXT)
        audio.pune_sunet("spin")
        simboluri = ['a', 'k', 'q', 'j', '10', 'exp', 'far', 'cleo', 'gandac']
        matrice = [[random.choice(simboluri) for _ in range(5)] for _ in range(3)]
        
        efect_animatie_speciala(15, matrice)
    else:
        incheie_speciala()

def efect_animatie_speciala(cadre_ramase, matrice_finala):
    global castig_speciala, rotiri_ramase
    if cadre_ramase > 0:
        simboluri_random = ['a', 'k', 'q', 'j', '10', 'exp', 'far', 'cleo', 'gandac']
        for row in range(3):
            for col in range(5):
                afiseaza_simbol_pe_rola(row, col, random.choice(simboluri_random))
        app.after(40, efect_animatie_speciala, cadre_ramase - 1, matrice_finala)
    else:
        audio.opreste_sunet("spin")
        for row in range(3):
            for col in range(5):
                afiseaza_simbol_pe_rola(row, col, matrice_finala[row][col])
        
        castig_spin = speciala.calculeaza_castig_matrice(matrice_finala, simbol_special, miza_curenta)
        
        if castig_spin > 0:
            audio.pune_sunet("win")
            castig_speciala += castig_spin
            lbl_mesaj.configure(text=f"EXPANDARE! +{castig_spin:.2f} RON", text_color=GOLD)
            
            for col in range(5):
                if matrice_finala[0][col] == simbol_special or matrice_finala[1][col] == simbol_special or matrice_finala[2][col] == simbol_special:
                    for row in range(3):
                        afiseaza_simbol_pe_rola(row, col, simbol_special)
                        
            app.after(2000, final_spin_speciala) 
        else:
            app.after(800, final_spin_speciala)

def final_spin_speciala():
    global rotiri_ramase
    rotiri_ramase -= 1
    executa_spin_speciala()

def incheie_speciala():
    global in_speciala, sold_curent, ultimul_castig, clipeste_gamble, asteapta_incasare
    in_speciala = False
    if castig_speciala > 0:
        sold_curent += castig_speciala
        ultimul_castig = castig_speciala
        lbl_mesaj.configure(text=f"TOTAL SPECIALĂ: {castig_speciala:.2f} RON", text_color=GOLD)
        update_display()
        
        # OPRIM GAMBLE-UL AICI: Ne asigurăm că rămâne ascuns
        clipeste_gamble = False
        btn_gamble.place_forget()
        
        # Lăsăm doar butonul de ÎNCASEAZĂ (fără dublaj)
        asteapta_incasare = True
        btn_start.configure(text="ÎNCASEAZĂ", text_color=GOLD, border_color=GOLD)
    else:
        lbl_mesaj.configure(text="SPECIALA A FOST GOALĂ...", text_color="white")
        update_display()
        btn_start.configure(text="START", text_color=GREEN_TEXT, border_color=GREEN_TEXT)

def scade_miza():
    global index_miza, miza_curenta
    if index_miza > 0 and not se_invarte and not asteapta_incasare and not in_speciala:
        index_miza -= 1
        miza_curenta = valori_miza[index_miza]
        update_display()

def creste_miza():
    global index_miza, miza_curenta
    if index_miza < len(valori_miza) - 1 and not se_invarte and not asteapta_incasare and not in_speciala:
        index_miza += 1
        miza_curenta = valori_miza[index_miza]
        update_display()

def action_max_bet():
    global index_miza, miza_curenta
    if not se_invarte and not asteapta_incasare and not in_speciala:
        index_miza = len(valori_miza) - 1
        miza_curenta = valori_miza[index_miza]
        update_display()

def afiseaza_simbol_pe_rola(row, col, simbol):
    img = dictionar_imagini.get(simbol)
    if img:
        celule_simboluri[row][col].configure(image=img, text="")
    else:
        celule_simboluri[row][col].configure(image=None, text=simbol.upper())

def efect_animatie(cadre_ramase, sold_nou, matrice_finala):
    global sold_curent, pierderi_consecutive, se_invarte, ultimul_castig, clipeste_gamble, asteapta_incasare
    if cadre_ramase > 0:
        simboluri_random = ['a', 'k', 'q', 'j', '10', 'exp', 'far', 'cleo', 'gandac']
        for row in range(3):
            for col in range(5):
                afiseaza_simbol_pe_rola(row, col, random.choice(simboluri_random))
        app.after(40, efect_animatie, cadre_ramase - 1, sold_nou, matrice_finala)
    else:
        audio.opreste_sunet("spin")
        for row in range(3):
            for col in range(5):
                afiseaza_simbol_pe_rola(row, col, matrice_finala[row][col])
        
        # ====================================================
        # SCANĂM ECRANUL DUPĂ SCATTERE (speciala.png)
        # ====================================================
        numar_carti = sum(rand.count('speciala') for rand in matrice_finala)
        
        if numar_carti >= 3:
            lbl_mesaj.configure(text="🔥 SPECIALĂ CÂȘTIGATĂ! 🔥", text_color=GOLD)
            pierderi_consecutive = 0
            audio.pune_sunet("win_speciala")
            # Așteptăm 1.5 secunde să vadă jucătorul că a prins cărțile, apoi lansăm speciala!
            app.after(1500, declanseaza_speciala)
            se_invarte = False
            return # Ieșim din funcție ca să nu evalueze restul ca pe un câștig normal
        # ====================================================
        
        if sold_nou > sold_curent:
            ultimul_castig = sold_nou - sold_curent
            lbl_mesaj.configure(text=f"CÂȘTIG: {ultimul_castig:.2f} RON", text_color=GREEN_TEXT)
            sold_curent = sold_nou
            audio.pune_sunet("win")
            pierderi_consecutive = 0
            # ====================================================
            # BLOCĂM JOCUL PE DURATA SUNETULUI DE CÂȘTIG
            # ====================================================
            se_invarte = True # Forțăm butoanele să rămână blocate!
            audio.pune_sunet("win")
            timp_sunet = audio.afla_durata("win")
            def deblocheaza_dupa_castig():
                global se_invarte, asteapta_incasare, clipeste_gamble
                clipeste_gamble = True
                btn_gamble.configure(fg_color=RED_GAMBLE)
                btn_gamble.place(relx=0.5, rely=0.5, anchor="center") 
                animatie_buton_gamble()
                
                asteapta_incasare = True
                btn_start.configure(text="ÎNCASEAZĂ", text_color=GOLD, border_color=GOLD)
                se_invarte = False # Abia acum lăsăm jucătorul să apese ceva!
                update_display()

            # Așteptăm să se termine sunetul, apoi activăm Gamble / Încasează
            app.after(timp_sunet, deblocheaza_dupa_castig)
            # ====================================================
        else:
            lbl_mesaj.configure(text="MAI ÎNCEARCĂ!", text_color="white")
            pierderi_consecutive += 1
            
        update_display()
        se_invarte = False

def spin_real(event=None):
    global sold_curent, se_invarte, clipeste_gamble, asteapta_incasare, in_speciala
    if se_invarte or in_speciala: return 
    
    if asteapta_incasare:
        asteapta_incasare = False
        clipeste_gamble = False 
        btn_gamble.place_forget() 
        btn_start.configure(text="START", text_color=GREEN_TEXT, border_color=GREEN_TEXT) 
        lbl_mesaj.configure(text="CÂȘTIG ÎNCASAT!", text_color="white")
        audio.opreste_sunet("win")
        return 
    
    if sold_curent >= miza_curenta:
        se_invarte = True
        sold_curent -= miza_curenta
        update_display()
        lbl_mesaj.configure(text="MULT NOROC!", text_color=GOLD)
        audio.pune_sunet("spin")
        sold_nou, matrice = sl.calculator_sanse(sold_curent, pierderi_consecutive, miza_curenta)
        efect_animatie(15, sold_nou, matrice)
    else:
        lbl_mesaj.configure(text="SOLD INSUFICIENT!", text_color="red")

app = ct.CTk()
app.state('zoomed') 
app.title("Book of Ra Deluxe")
app.configure(fg_color=BG_COLOR)

screen_w = app.winfo_screenwidth()
screen_h = app.winfo_screenheight()

try:
    poza_desert = Image.open(cale_background)
    bg_img = ct.CTkImage(light_image=poza_desert, dark_image=poza_desert, size=(screen_w, screen_h))
    lbl_bg = ct.CTkLabel(app, image=bg_img, text="")
    lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)
    lbl_bg.lower()
except FileNotFoundError:
    print(f"Notă: Nu s-a găsit '{cale_background}'.")

grid_outer = ct.CTkFrame(app, fg_color=GOLD, border_width=4, border_color=GOLD)
grid_outer.pack(pady=(80, 5))
grid_frame = ct.CTkFrame(grid_outer, fg_color=REEL_BG)
grid_frame.pack(padx=5, pady=5)

for row in range(3):
    for col in range(5):
        cell = ct.CTkFrame(grid_frame, width=210, height=190, fg_color="transparent", border_width=1, border_color="#222222")
        cell.grid(row=row, column=col, padx=1, pady=1)
        cell.grid_propagate(False)
        lbl = ct.CTkLabel(cell, text="-", font=("Arial Black", 50), text_color="white")
        lbl.place(relx=0.5, rely=0.5, anchor="center")
        celule_simboluri[row][col] = lbl

control_panel = ct.CTkFrame(app, fg_color=PANEL_BG, height=140, border_width=3, border_color=GOLD)
control_panel.pack(side="bottom", fill="x", padx=30, pady=(0, 20))
control_panel.pack_propagate(False) 

left_container = ct.CTkFrame(control_panel, fg_color="transparent")
left_container.pack(side="left", padx=20, expand=True)

miza_box = ct.CTkFrame(left_container, fg_color="transparent")
miza_box.pack(side="left")
ct.CTkLabel(miza_box, text="MIZĂ", font=("Arial Black", 12), text_color="white").pack()
miza_btns = ct.CTkFrame(miza_box, fg_color="transparent")
miza_btns.pack()
ct.CTkButton(miza_btns, text="-", width=35, height=35, font=("Arial Black", 18), fg_color="#333333", command=scade_miza).pack(side="left", padx=2)
lbl_miza_curenta = ct.CTkLabel(miza_btns, text=f"{miza_curenta:.2f}", font=("Arial", 28, "bold"), text_color=GOLD)
lbl_miza_curenta.pack(side="left", padx=15)
ct.CTkButton(miza_btns, text="+", width=35, height=35, font=("Arial Black", 18), fg_color="#333333", command=creste_miza).pack(side="left", padx=2)

gamble_box = ct.CTkFrame(left_container, width=120, height=80, fg_color="transparent")
gamble_box.pack(side="left", padx=15)
gamble_box.pack_propagate(False)
btn_gamble = ct.CTkButton(gamble_box, text="GAMBLE\n(DUBLAJ)", width=110, height=60, font=("Arial Black", 14), fg_color=RED_GAMBLE, command=action_gamble)

info_container = ct.CTkFrame(control_panel, fg_color="transparent")
info_container.pack(side="left", expand=True)
lbl_mesaj = ct.CTkLabel(info_container, text="ALEGEȚI MIZA", font=("Arial", 26, "bold"), text_color="white")
lbl_mesaj.pack()
lbl_sold = ct.CTkLabel(info_container, text=f"SOLD: {sold_curent:.2f}", font=("Arial", 22, "bold"), text_color="white")
lbl_sold.pack()

right_container = ct.CTkFrame(control_panel, fg_color="transparent")
right_container.pack(side="right", padx=20, expand=True)

ct.CTkButton(right_container, text="CUMPĂRĂ\nSPECIALĂ", width=120, height=65, font=("Arial Black", 13), 
             fg_color=PURPLE_SPEC, text_color=GOLD, border_width=2, border_color=GOLD, command=deschide_meniu_speciala).pack(side="left", padx=10)

ct.CTkButton(right_container, text="MIZĂ\nMAX.", width=100, height=65, font=("Arial Black", 15), 
             fg_color="#222222", command=action_max_bet).pack(side="left", padx=10)

btn_start = ct.CTkButton(right_container, text="START", width=170, height=85, fg_color="#0a2a0a", 
                         text_color=GREEN_TEXT, font=("Arial Black", 26), border_width=3, border_color=GREEN_TEXT, command=spin_real) 
btn_start.pack(side="left", padx=10)

def inceput():
    incarca_imagini() 
    simboluri_random = ['a', 'k', 'q', 'j', '10', 'exp', 'far', 'cleo', 'gandac', 'speciala']
    for row in range(3):
        for col in range(5):
            afiseaza_simbol_pe_rola(row, col, random.choice(simboluri_random))
            
    app.bind_all('<space>', spin_real) 
    app.bind_all('<Return>', spin_real) 
    
    # ==========================================
    # SCUTUL ANTI-CRASH GLOBAL
    # ==========================================
    def prinde_erori(exc, val, tb):
        print("\n" + "!"*50)
        print("🚨 EROARE PRINSĂ CA SĂ NU DEA CRASH APARATUL 🚨")
        traceback.print_exception(exc, val, tb)
        print("!"*50 + "\n")
        
        # În caz că eroarea a apărut în timpul unui spin, 
        # deblocăm aparatul ca să poți da o nouă rotire!
        global se_invarte
        se_invarte = False 
        
    app.report_callback_exception = prinde_erori
    # ==========================================
    
    app.focus_force()
    app.mainloop()

if __name__ == "__main__":
    inceput()