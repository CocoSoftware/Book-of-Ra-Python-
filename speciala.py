import random
import os

plati = {
    'a':   {3: 2.50,  4: 20,    5: 75},
    'k':   {3: 2.50,  4: 20,    5: 75},
    'q':   {3: 2.50,  4: 12.50, 5: 50},
    'j':   {3: 2.50,  4: 12.50, 5: 50},
    '10':  {3: 2.50,  4: 12.50, 5: 50},
    'exp': {2: 5,     3: 50,    4: 500,   5: 2500},
    'far': {2: 2.50,  3: 20,    4: 200,   5: 1000},
    'cleo':{2: 2.50,  3: 15,    4: 50,    5: 375},
    'gandac':{2: 2.50, 3: 15,    4: 50,    5: 350}
}

simboluri_disponibile = ['a', 'k', 'q', 'j', '10', 'exp', 'far', 'cleo', 'gandac']
def extrage_simbol():
    #Alege simbolul expandabil cu probabilități reale de cazino (multe gherle) 
    simboluri = ['a', 'k', 'q', 'j', '10', 'exp', 'far', 'cleo', 'gandac']
    probabilitati = [15, 15, 20, 20, 20, 1, 2, 3, 4]
    simbol_ales = random.choices(simboluri, weights=probabilitati, k=1)[0]
    return simbol_ales

def calculeaza_castig_matrice(matrice, simbol_extras, bet):
    role_simbol = 0
    for col in range(5):
        if matrice[0][col] == simbol_extras or matrice[1][col] == simbol_extras or matrice[2][col] == simbol_extras:
            role_simbol += 1
    if role_simbol in plati.get(simbol_extras, {}):
        return bet * plati[simbol_extras][role_simbol]
    return 0

def generare_consola(suma, bet):
    os.system("cls")
    simbol_extras = random.choice(simboluri_disponibile)
    print(f"Simbol extras: {simbol_extras}\n") 
    castig_total_speciala = 0
    for _ in range(1, 11):
        matrice_rotire = []
        for _ in range(3):
            rand = [random.choice(simboluri_disponibile) for _ in range(5)]
            matrice_rotire.append(rand)
            print(f"{rand[0]}\t{rand[1]}\t{rand[2]}\t{rand[3]}\t{rand[4]}")
        role_simbol = 0 
        for col in range(5):
            if matrice_rotire[0][col] == simbol_extras or matrice_rotire[1][col] == simbol_extras or matrice_rotire[2][col] == simbol_extras:
                role_simbol += 1   
        if role_simbol in plati[simbol_extras]: 
            castig_spin = bet * plati[simbol_extras][role_simbol] * 10
            castig_total_speciala += castig_spin
            print(f"Expandare pe {role_simbol} role, castig: {castig_spin:.2f}")
        else:
            print("Fara castig\n")
        print() 
        
    print(f"Castig total speciala: {castig_total_speciala:.2f}")

