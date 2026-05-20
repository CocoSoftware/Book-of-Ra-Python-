import random
import os
def generare_linii_necastigatoare(simboluri):
    os.system("cls")
    print("Sansa pierduta")
    simbol_1, simbol_2, simbol_3, simbol_4, simbol_5=random.sample(simboluri, 5)
    print(f"{simbol_1}\t{simbol_2}\t{simbol_3}\t{simbol_4}\t{simbol_5}")
    print(f"{simbol_3}\t{simbol_4}\t{simbol_5}\t{simbol_1}\t{simbol_2}")
    print(f"{simbol_5}\t{simbol_1}\t{simbol_2}\t{simbol_3}\t{simbol_4}")
    rand_1=[simbol_1, simbol_2,simbol_3,simbol_4, simbol_5]
    rand_2=[simbol_3,simbol_4,simbol_5,simbol_1,simbol_2]
    rand_3=[simbol_5,simbol_1,simbol_2,simbol_3,simbol_4]
    matrice=[rand_1,rand_2,rand_3]
    return matrice

def generare_linii(simboluri, mod):
    simbol_1, simbol_2, simbol_3, simbol_4, simbol_5=random.sample(simboluri, 5)
    if mod == 1:
        print(f"{simbol_1}\t{simbol_2}\t{simbol_3}\t{simbol_4}\t{simbol_5}\t", end="\t")
        rand=[simbol_1, simbol_2, simbol_3, simbol_4, simbol_5]
        return rand
    elif mod == 2:
        print(f"{simbol_1}\t{simbol_3}\t{simbol_5}\t{simbol_2}\t{simbol_1}\t", end="\t")
        rand=[simbol_1, simbol_3, simbol_5, simbol_2, simbol_1]
        return rand
    elif mod == 3:
        print(f"{simbol_4}\t{simbol_1}\t{simbol_4}\t{simbol_2}\t{simbol_3}\t", end="\t")
        rand=[simbol_4, simbol_1, simbol_4, simbol_2, simbol_3]
        return rand
def main(suma, bet, simbol_afisare):
        plati = {
            "exp": {2: 5, 3: 50, 4: 500, 5: 2500},
            "far":     {2: 2.50,  3: 20,  4: 200,  5: 1000},
            "cleo":  {2: 2.50,  3: 15,  4: 50,  5: 375},
            "gandac":     {2: 2.50,  3: 15,  4: 50,  5: 350},
        }
        simboluri=['a', 'k', 'q','j', '10'] 
        linie=random.randint(2,5)
        numar_aparitii=random.randint(2,5)
        match linie:
            case 1:
                os.system("cls")
                rand_1=generare_linii(simboluri, random.randint(1, 3))
                print()
                if numar_aparitii == 5:
                    print(f"{simbol_afisare}\t" * numar_aparitii, end="")
                    rand_2=[simbol_afisare] * 5
                else:
                    print(f"{simbol_afisare}\t" * numar_aparitii, end="")
                    rand_2=[simbol_afisare] * numar_aparitii
                    aux=random.choice(simboluri)
                    for _ in range(5 - numar_aparitii):
                        print(f"{aux}", end="\t")
                        rand_2.append(aux)
                print()
                rand_3=generare_linii(simboluri, random.randint(2, 3))
                print()
                suma += bet * plati[simbol_afisare][numar_aparitii]
                print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}") 
                matrice=[rand_1, rand_2, rand_3]
                return suma, matrice
            case 2:
                os.system("cls")
                if numar_aparitii == 5:
                    print(f"{simbol_afisare}\t" * numar_aparitii, end="")
                    rand_1=[simbol_afisare] * 5
                else:
                    print(f"{simbol_afisare}\t" * numar_aparitii, end="")
                    rand_1=[simbol_afisare] * numar_aparitii
                    aux=random.choice(simboluri)
                    for _ in range(5 - numar_aparitii):
                        print(f"{aux}", end="\t")
                        rand_1.append(aux)

                print()
                rand_2=generare_linii(simboluri, random.randint(1, 3))
                print()
                rand_3=generare_linii(simboluri, random.randint(2, 3))
                print()
                suma += bet * plati[simbol_afisare][numar_aparitii]
                print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}")
                matrice=[rand_1, rand_2, rand_3]
                return suma, matrice
            case 3:
                os.system("cls")
                rand_1=generare_linii(simboluri, random.randint(2, 3))
                print()
                rand_2=generare_linii(simboluri, random.randint(1, 3))
                print()
                if numar_aparitii == 5:
                    print(f"{simbol_afisare}\t" * numar_aparitii, end="")
                    rand_3=[simbol_afisare] * 5
                else:
                    print(f"{simbol_afisare}\t" * numar_aparitii, end="")
                    aux=random.choice(simboluri)
                    rand_3=[simbol_afisare]*numar_aparitii
                    for _ in range(5 - numar_aparitii):
                        print(f"{aux}", end="\t")
                        rand_3.append(aux)
                print()
                suma += bet * plati[simbol_afisare][numar_aparitii]
                print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}") 
                matrice=[rand_1, rand_2, rand_3]
                return suma, matrice
            case 4:
                os.system("cls")
                s1, s2, s3, s4 = random.sample(simboluri, 4)
                if numar_aparitii == 5:
                    print(f"{simbol_afisare}\t{s1}\t{s3}\t{s4}\t{simbol_afisare}", end="\t")
                    rand_1=[simbol_afisare,s1,s3,s4,simbol_afisare]
                    print()
                    print(f"{s1}\t{simbol_afisare}\t{s2}\t{simbol_afisare}\t{s3}", end="\t")
                    rand_2=[s1,simbol_afisare,s2,simbol_afisare,s3]
                    print(f"{s2}\t{s1}\t{simbol_afisare}\t{s3}\t{s4}", end="\t")
                    print()
                    rand_3=[s2,s1,simbol_afisare,s3,s4]
                    print()
                    suma += bet * plati[simbol_afisare][numar_aparitii]
                    print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}") 
                    matrice=[rand_1, rand_2, rand_3]
                    return suma, matrice
                if numar_aparitii == 4:
                    print(f"{simbol_afisare}\t{s2}\t{s3}\t{s1}\t{s4}", end="\t") 
                    rand_1=[simbol_afisare,s2,s3,s1,s4]       
                    print()       
                    print(f"{s1}\t{simbol_afisare}\t{s2}\t{simbol_afisare}\t{s3}", end="\t")     
                    rand_2=[s1,simbol_afisare,s2,simbol_afisare,s3]  
                    print()            
                    print(f"{s2}\t{s1}\t{simbol_afisare}\t{s3}\t{s4}", end="\t")     
                    rand_3=[s2,s1,simbol_afisare,s3,s4]        
                    print()      
                    suma += bet * plati[simbol_afisare][numar_aparitii]
                    print()
                    print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}") 
                    matrice=[rand_1, rand_2, rand_3]
                    return suma, matrice
                if numar_aparitii == 3:
                    print(f"{simbol_afisare}\t{s2}\t{s2}\t{s3}\t{s4}", end="\t")  
                    rand_1=[simbol_afisare,s2,s2,s3,s4]                
                    print()
                    print(f"{s1}\t{simbol_afisare}\t{s2}\t{s4}\t{s3}", end="\t")
                    rand_2=[s1,simbol_afisare,s2,s4,s3]
                    print(f"{s2}\t{s1}\t{simbol_afisare}\t{s3}\t{s4}", end="\t")
                    print()
                    rand_3=[s2,s1,simbol_afisare,s3,s4]
                    suma += bet * plati[simbol_afisare][numar_aparitii]
                    print()
                    matrice=[rand_1, rand_2, rand_3]
                    print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}") 
                    return suma, matrice
                if numar_aparitii == 2:
                    print(f"{simbol_afisare}\t{s1}\t{s3}\t{s2}\t{s4}", end="\t")
                    print()
                    rand_1=[simbol_afisare,s1,s3,s2,s4]
                    print(f"{s1}\t{simbol_afisare}\t{s1}\t{s4}\t{s3}", end="\t")
                    print()
                    rand_2=[s1,simbol_afisare,s1,s4,s3]
                    print(f"{s4}\t{s3}\t{s2}\t{s1}\t{s2}", end="\t")
                    print()
                    rand_3=[s4,s3,s2,s1,s2]
                    suma += bet * plati[simbol_afisare][numar_aparitii]
                    print()
                    print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}") 
                    matrice=[rand_1, rand_2, rand_3]
                    return suma, matrice
            case 5:
                os.system("cls")
                s1, s2, s3, s4 = random.sample(simboluri, 4)
                if numar_aparitii == 5:
                    print(f"{s2}\t{s1}\t{simbol_afisare}\t{s3}\t{s4}", end="\t")
                    rand_1=[s2,s1,simbol_afisare,s3,s4]
                    print()
                    print(f"{s1}\t{simbol_afisare}\t{s2}\t{simbol_afisare}\t{s3}", end="\t")
                    print()
                    rand_2=[s1,simbol_afisare,s2,simbol_afisare,s3]
                    print(f"{simbol_afisare}\t{s2}\t{s1}\t{s4}\t{simbol_afisare}", end="\t")
                    rand_3=[simbol_afisare,s2,s1,s4,simbol_afisare]
                    print()
                    suma += bet * plati[simbol_afisare][numar_aparitii]
                    matrice=[rand_1, rand_2, rand_3]
                    print()
                    print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}")
                    return suma, matrice 
                if numar_aparitii == 4:
                    print(f"{s2}\t{s1}\t{simbol_afisare}\t{s3}\t{s4}", end="\t")
                    print()
                    rand_1=[s2,s1,simbol_afisare,s3,s4]
                    print(f"{s1}\t{simbol_afisare}\t{s2}\t{simbol_afisare}\t{s3}", end="\t")
                    print()
                    rand_2=[s1,simbol_afisare,s2,simbol_afisare,s3]
                    print(f"{simbol_afisare}\t{s3}\t{s1}\t{s1}\t{s4}", end="\t")
                    print()
                    rand_3=[simbol_afisare,s3,s1,s1,s4]
                    suma += bet * plati[simbol_afisare][numar_aparitii]
                    print()
                    print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}") 
                    matrice=[rand_1, rand_2, rand_3]
                    return suma, matrice
                if numar_aparitii == 3:
                    print(f"{s2}\t{s1}\t{simbol_afisare}\t{s3}\t{s4}", end="\t")
                    print()
                    rand_1=[s2,s1,simbol_afisare,s3,s4]
                    print(f"{s1}\t{simbol_afisare}\t{s2}\t{s4}\t{s3}", end="\t")
                    print()
                    rand_2=[s1,simbol_afisare,s2,s4,s3]
                    print(f"{simbol_afisare}\t{s3}\t{s4}\t{s1}\t{s4}", end="\t")
                    print()
                    rand_3=[simbol_afisare,s3,s4,s1,s4]
                    matrice=[rand_1, rand_2, rand_3]
                    suma += bet * plati[simbol_afisare][numar_aparitii]
                    print()
                    print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}")
                    return suma, matrice
                if numar_aparitii == 2:
                    print(f"{s4}\t{s3}\t{s2}\t{s1}\t{s2}", end="\t")
                    print()
                    rand_1=[s4,s3,s2,s1,s2]
                    print(f"{s1}\t{simbol_afisare}\t{s1}\t{s4}\t{s3}", end="\t")
                    print()
                    rand_2=[s1,simbol_afisare,s1,s4,s3]
                    print(f"{simbol_afisare}\t{s1}\t{s1}\t{s3}\t{s4}", end="\t")
                    print()
                    rand_3=[simbol_afisare,s1,s1,s3,s4]
                    suma += bet * plati[simbol_afisare][numar_aparitii]
                    print()
                    print(f"Suma este: {suma:.2f}, castig_bet: {bet*plati[simbol_afisare][numar_aparitii]} termen_inmultire: {plati[simbol_afisare][numar_aparitii]}")
                    matrice=[rand_1, rand_2, rand_3]
                    return suma, matrice
def necasigator(mod, suma):
    if mod == 1:
        simboluri=['a', 'k', 'q','j', '10'] 
        matrice=generare_linii_necastigatoare(simboluri)
        return suma, matrice
    else:
        simboluri=['a', 'k', 'q','j', '10',"exp", "far", "cleo", "gandac"] 
        matrice=generare_linii_necastigatoare(simboluri)
        return suma, matrice
    
#main(50,50,'cleo')