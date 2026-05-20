import pygame
import os

# Inițializăm modulul de sunet
try:
    pygame.mixer.init()
except Exception as e:
    print(f"Nu s-a putut inițializa sunetul: {e}")

# Dicționar pentru a ține evidența sunetelor
sunete_active = {}

def pune_sunet(nume_sunet, repetare=0):
    """Redă sunetul, tăind orice suprapunere (anti-spam)"""
    try:
        # Tăiem sunetul vechi dacă există
        if nume_sunet in sunete_active:
            sunete_active[nume_sunet].stop()
            
        # Punem sunetul nou
        cale = f"sunete/{nume_sunet}.mp3"
        if os.path.exists(cale):
            sunet = pygame.mixer.Sound(cale)
            sunet.play(loops=repetare)
            sunete_active[nume_sunet] = sunet 
    except Exception as e:
        pass # Ignorăm subtil dacă fișierul lipsește

def opreste_sunet(nume_sunet, fade_ms=50): 
    """Oprește sunetul rapid și curat"""
    if nume_sunet in sunete_active:
        sunete_active[nume_sunet].fadeout(fade_ms)
def afla_durata(nume_sunet):
    """Citește fișierul MP3 și returnează durata lui în milisecunde"""
    try:
        cale = f"sunete/{nume_sunet}.mp3"
        if os.path.exists(cale):
            sunet = pygame.mixer.Sound(cale)
            # get_length() dă durata în secunde (ex: 2.5). O înmulțim cu 1000 pentru milisecunde.
            return int(sunet.get_length() * 1000)
    except Exception as e:
        pass
    return 2000 # Dacă nu găsește sunetul, așteaptă 2 secunde din oficiu ca să nu blocheze jocul