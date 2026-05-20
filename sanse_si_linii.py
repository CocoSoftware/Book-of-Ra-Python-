import random
import generare_caractere_speciale as gcs
import generare_caractere_basic as gcb
def configuratie_castig(suma, bet):
    float(suma)
    sansa_speciala=random.randint(0,100)
    if sansa_speciala >= 95:
        print("Speciala castigata")
        simboluri_random = ['a', 'k', 'q', 'j', '10', 'exp', 'far', 'cleo', 'gandac']
        s1,s2,s3,s4=random.sample(simboluri_random, 4)
        speciala="speciala"
        print("Speciala a fost castigata\n")
        nr_speciale=random.randint(3,4)
        if nr_speciale==4:
            rand_1=[s1,s3,speciala,s4,s2]
            rand_2=[speciala, s2,s1,s3,s4]
            rand_3=[s3,speciala, s1,s2,speciala]
            r1,r2,r3=random.sample([rand_1,rand_2,rand_3],3)
            matrice=[r1,r2,r3]
            return suma, matrice
        else:
            rand_1=[s1,s3,speciala,s4,s2]
            rand_2=[speciala, s2,s1,s3,s4]
            rand_3=[s3,speciala, s1,s2,s3]
            r1,r2,r3=random.sample([rand_1,rand_2,rand_3],3)
            matrice=[r1,r2,r3]
            return suma, matrice
    else:
        simboluri=["exp", "far", "cleo", "gandac",'a', 'k', 'q','j', '10']
        simbol_afisare=random.choice(simboluri)   
        if simbol_afisare in ["exp", "far", "cleo", "gandac"]:
            sansa_micsorata=random.randint(1,3)
            print(f"Sansa micsorare declansata, {sansa_micsorata}")
            if sansa_micsorata == 2:
                return gcs.main(suma, bet, simbol_afisare)
            else:
                return gcb.main(suma,bet, random.choice(['a', 'k', 'q','j', '10']))
        else:
            return gcb.main(suma, bet, simbol_afisare)
def calculator_sanse(suma,pierdere,bet):
    #return configuratie_castig(suma,bet)
    suma_folosita=suma
    int(suma_folosita)
    if pierdere>=50:
        return True
    if suma_folosita < 50:
        randomizer=10
        randomizer_2=33.3
        # per 1000: aprox 250 castig, 750+- pierdere * 15 average 
    elif suma_folosita >= 50 and suma_folosita <= 1000:
        randomizer=12
        randomizer_2=33.3
        # per 1000: aprox 215 castig, 785- pierdere * 15 average
    elif suma_folosita > 1000 and suma_folosita < 5000:
        randomizer = 13
        randomizer_2=33.3
        # per 1000: aprox 180 castig, 820+- pierdere * 15 average
    elif suma_folosita >= 5000 and suma_folosita<100000:
        randomizer = 10
        randomizer_2=50
        # per 1000: aprox 160 castig, 840+- pierdere * 15 average
    elif suma_folosita >= 100000:
        randomizer = 10
        randomizer_2 = 80
        # per 1000: aprox 100 castig, 900+- pierder * 15 average
    stop=1
    sansa_castig=1
    sansa_pierdere=1
    while stop!=10:
        stop+=1
        numar_random=random.randint(1, randomizer)
        rezultat=100/numar_random
        if rezultat >= randomizer_2 and rezultat <= 100:
            sansa_castig+=1
        else:
            sansa_pierdere+=1
    if sansa_castig>sansa_pierdere:
        return configuratie_castig(suma, bet)
    elif sansa_castig == sansa_pierdere:
        print("Sansa egala, recalculare")
        return calculator_sanse(suma, pierdere, bet)
    else:
        return gcs.necasigator(random.randint(1,2), suma)