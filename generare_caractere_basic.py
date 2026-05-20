import random
import os

def generare_linii(simbol_afisare, mod):
    simboluri = ['a', 'k', 'q', 'j', '10']
    simboluri.remove(simbol_afisare)
    s1, s2, s3, s4 = random.sample(simboluri, 4)
    if mod == 1:
        print(f"{s1}\t{s2}\t{s3}\t{s4}\t{s4}\t", end="\t")
        rand=[s4, s1, s4, s2, s3]
        return rand
    elif mod == 2:
        print(f"{s1}\t{s3}\t{s1}\t{s2}\t{s1}\t", end="\t")
        rand=[s4, s1, s4, s2, s3]
        return rand
    elif mod == 3:
        print(f"{s4}\t{s1}\t{s4}\t{s2}\t{s3}\t", end="\t")
        rand=[s4, s1, s4, s2, s3]
        return rand

def main(suma, bet, simbol_afisare):
    print("f")
    plati = {
            'a':   {3: 2.50,  4: 20,    5: 75},
            'k':   {3: 2.50,  4: 20,    5: 75},
            'q':   {3: 2.50,  4: 12.50, 5: 50},
            'j':   {3: 2.50,  4: 12.50, 5: 50},
            '10':  {3: 2.50,  4: 12.50, 5: 50},
        }
    simboluri = ['a', 'k', 'q', 'j', '10']
    linie = random.randint(1, 5)
    numar_aparitii = random.randint(3, 5)
    match linie:
        case 1:
            os.system("cls")
            if numar_aparitii == 5:
                rand_1 = generare_linii(simbol_afisare, random.randint(1, 3))
                print()
                print(f"{simbol_afisare}\t" * 5, end="\t")
                rand_2 = [simbol_afisare] * 5
                print()
                rand_3 = generare_linii(simbol_afisare, random.randint(2, 3))
                print()
                suma += bet * plati[simbol_afisare][numar_aparitii]
                print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}") 
                matrice = [rand_1, rand_2, rand_3]
                return suma, matrice
            else:
                rand_1 = generare_linii(simbol_afisare, random.randint(2, 3))
                print()
                print(f"{simbol_afisare}\t" * numar_aparitii, end="")
                rand_2 = [simbol_afisare] * numar_aparitii
                simboluri.remove(simbol_afisare)
                for _ in range(5 - numar_aparitii):
                    aux = random.choice(simboluri)
                    print(f"{aux}", end="\t")
                    rand_2.append(aux)
                print()
                rand_3 = generare_linii(simbol_afisare, random.randint(1, 3))
                print()
                suma += bet * plati[simbol_afisare][numar_aparitii]
                print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}") 
                matrice = [rand_1, rand_2, rand_3]
                return suma, matrice
        case 2:
            os.system("cls")
            if numar_aparitii == 5:
                print(f"{simbol_afisare}\t" * 5, end="\t")
                rand_1 = [simbol_afisare] * 5
                print()
                rand_2 = generare_linii(simbol_afisare, random.randint(1, 3))
                print()
                rand_3 = generare_linii(simbol_afisare, random.randint(2, 3))
                print()
                suma += bet * plati[simbol_afisare][numar_aparitii]
                print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}")
                matrice = [rand_1, rand_2, rand_3]
                return suma, matrice
            else:
                print(f"{simbol_afisare}\t" * numar_aparitii, end="")
                rand_1 = [simbol_afisare] * numar_aparitii
                simboluri.remove(simbol_afisare)
                for _ in range(5 - numar_aparitii):
                    aux = random.choice(simboluri)
                    print(f"{aux}", end="\t")
                    rand_1.append(aux)
                print()
                rand_2 = generare_linii(simbol_afisare, random.randint(1, 3))
                print()
                rand_3 = generare_linii(simbol_afisare, random.randint(2, 3))
                print()
                suma += bet * plati[simbol_afisare][numar_aparitii]
                print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}") 
                matrice = [rand_1, rand_2, rand_3]
                return suma, matrice
        case 3:
            os.system("cls")
            if numar_aparitii == 5:
                rand_1 = generare_linii(simbol_afisare, random.randint(2, 3))
                print()
                rand_2 = generare_linii(simbol_afisare, random.randint(1, 3))
                print()
                print(f"{simbol_afisare}\t" * 5, end="\t")
                rand_3 = [simbol_afisare] * 5
                print()
                suma += bet * plati[simbol_afisare][numar_aparitii]
                print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}") 
                matrice = [rand_1, rand_2, rand_3]
                return suma, matrice
            else:
                rand_1 = generare_linii(simbol_afisare, random.randint(2, 3))
                print()
                rand_2 = generare_linii(simbol_afisare, random.randint(1, 3))
                print()
                print(f"{simbol_afisare}\t" * numar_aparitii, end="")
                rand_3 = [simbol_afisare] * numar_aparitii
                simboluri.remove(simbol_afisare)
                for _ in range(5 - numar_aparitii):
                    aux = random.choice(simboluri)
                    print(f"{aux}", end="\t")
                    rand_3.append(aux)
                print()
                suma += bet * plati[simbol_afisare][numar_aparitii]
                print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}") 
                matrice = [rand_1, rand_2, rand_3]
                return suma, matrice
        case 4:
            os.system("cls")
            simboluri.remove(simbol_afisare)
            s1, s2, s3, s4 = random.sample(simboluri, 4)
            lista_mijloc = random.sample(simboluri, 3)
            mijloc = "\t".join(lista_mijloc)
            if numar_aparitii == 5:
                print(f"{simbol_afisare}\t{mijloc}\t{simbol_afisare}", end="\t")
                print()
                print(f"{s1}\t{simbol_afisare}\t{s2}\t{simbol_afisare}\t{s3}", end="\t")
                print()
                print(f"{s2}\t{s1}\t{simbol_afisare}\t{s3}\t{s4}", end="\t")
                print()
                suma += bet * plati[simbol_afisare][numar_aparitii]
                print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}") 
                rand_1 = [simbol_afisare, lista_mijloc[0], lista_mijloc[1], lista_mijloc[2], simbol_afisare]
                rand_2 = [s1, simbol_afisare, s2, simbol_afisare, s3]
                rand_3 = [s2, s1, simbol_afisare, s3, s4]
                matrice = [rand_1, rand_2, rand_3]
                return suma, matrice
            if numar_aparitii == 4:
                print(f"{simbol_afisare}\t{mijloc}\t{s4}", end="\t")
                print()
                print(f"{s1}\t{simbol_afisare}\t{s2}\t{simbol_afisare}\t{s3}", end="\t")
                print()
                print(f"{s2}\t{s1}\t{simbol_afisare}\t{s3}\t{s4}", end="\t")
                print()
                suma += bet * plati[simbol_afisare][numar_aparitii]
                print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}") 
                rand_1 = [simbol_afisare, lista_mijloc[0], lista_mijloc[1], lista_mijloc[2], s4]
                rand_2 = [s1, simbol_afisare, s2, simbol_afisare, s3]
                rand_3 = [s2, s1, simbol_afisare, s3, s4]
                matrice = [rand_1, rand_2, rand_3]
                return suma, matrice
            if numar_aparitii == 3:
                print(f"{simbol_afisare}\t{mijloc}\t{s4}", end="\t")
                print()
                print(f"{s1}\t{simbol_afisare}\t{s2}\t{s4}\t{s3}", end="\t")
                print()
                print(f"{s2}\t{s1}\t{simbol_afisare}\t{s3}\t{s4}", end="\t")
                print()
                suma += bet * plati[simbol_afisare][numar_aparitii]
                print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}") 
                rand_1 = [simbol_afisare, lista_mijloc[0], lista_mijloc[1], lista_mijloc[2], s4]
                rand_2 = [s1, simbol_afisare, s2, s4, s3]
                rand_3 = [s2, s1, simbol_afisare, s3, s4]
                matrice = [rand_1, rand_2, rand_3]
                return suma, matrice
        case 5:
            os.system("cls")
            simboluri.remove(simbol_afisare)
            s1, s2, s3, s4 = random.sample(simboluri, 4)
            lista_mijloc = random.sample(simboluri, 3)
            mijloc = "\t".join(lista_mijloc)
            if numar_aparitii == 5:
                print(f"{s2}\t{s1}\t{simbol_afisare}\t{s3}\t{s4}", end="\t")
                print()
                print(f"{s1}\t{simbol_afisare}\t{s2}\t{simbol_afisare}\t{s3}", end="\t")
                print()
                print(f"{simbol_afisare}\t{mijloc}\t{simbol_afisare}", end="\t")
                print()
                suma += bet * plati[simbol_afisare][numar_aparitii]
                print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}")
                rand_1 = [s2, s1, simbol_afisare, s3, s4]
                rand_2 = [s1, simbol_afisare, s2, simbol_afisare, s3]
                rand_3 = [simbol_afisare, lista_mijloc[0], lista_mijloc[1], lista_mijloc[2], simbol_afisare]
                matrice = [rand_1, rand_2, rand_3]
                return suma, matrice
            if numar_aparitii == 4:
                print(f"{s2}\t{s1}\t{simbol_afisare}\t{s3}\t{s4}", end="\t")
                print()
                print(f"{s1}\t{simbol_afisare}\t{s2}\t{simbol_afisare}\t{s3}", end="\t")
                print()
                print(f"{simbol_afisare}\t{mijloc}\t{s4}", end="\t")
                print()
                suma += bet * plati[simbol_afisare][numar_aparitii]
                print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}") 
                rand_1 = [s2, s1, simbol_afisare, s3, s4]
                rand_2 = [s1, simbol_afisare, s2, simbol_afisare, s3]
                rand_3 = [simbol_afisare, lista_mijloc[0], lista_mijloc[1], lista_mijloc[2], s4]
                matrice = [rand_1, rand_2, rand_3]
                return suma, matrice
            if numar_aparitii == 3:
                print(f"{s2}\t{s1}\t{simbol_afisare}\t{s3}\t{s4}", end="\t")
                print()
                print(f"{s1}\t{simbol_afisare}\t{s2}\t{s4}\t{s3}", end="\t")
                print()
                print(f"{simbol_afisare}\t{mijloc}\t{s4}", end="\t")
                print()
                suma += bet * plati[simbol_afisare][numar_aparitii]
                print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}")
                rand_1 = [s2, s1, simbol_afisare, s3, s4]
                rand_2 = [s1, simbol_afisare, s2, s4, s3]
                rand_3 = [simbol_afisare, lista_mijloc[0], lista_mijloc[1], lista_mijloc[2], s4]
                matrice = [rand_1, rand_2, rand_3]
                return suma, matrice

#main(50,50,'a')