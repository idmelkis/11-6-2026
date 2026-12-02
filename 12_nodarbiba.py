# Uzdevums (procentu darbs):
# Izveidojat divus mainīgos - svars un distance
svars = 10
distance = 10.0

# Uzrakstāt divas funkcijas kas pielieto šos mainīgos - 
# 1) aprēķināt piegādi un 2) izvadīt piegādes tipu

# 1) Aprēķināt piegādi; izvada piegādes cenu, kas tiek aprēķināti šādi - 
# Svars līdz 2kg - EUR3
# Svars no 2 līdz 5kg - EUR5
# Svars > 5kg - EUR8
# Tad pievieno EUR0.10 par katru kilometru
def aprekinat_piegadi(svars, distance):
    rezultats = 0
    if svars > 0 and svars < 2:
        rezultats = 3
    elif svars >= 2 and svars < 5:
        rezultats = 5
    else:
        rezultats = 8
    return rezultats + (distance * 0.10)

# 2) Piegādes tips izvada 
# 'Vietējā' ja distance < 10km
# 'Reģionālā' ja distance ir 10-50km
# 'Gara distance' ja distance >50km
def piegades_tips(distance):
    if distance < 10:
        print('Vietējā')
    elif distance >= 10 and distance < 50:
        print('Reģionālā')
    else:
        print('Gara distance')

# Izsaucat šīs funkcijas ar testa datiem.
print(aprekinat_piegadi(svars, distance))
piegades_tips(distance)

# Uzdevums: Izveidot programmu, kurā lietotājs vārdnīcā ievada sekojošos datus:
# Cilvēka vārds, uzvārds, vecums un dzīvesvieta
# vārdnīca = {}
# vārdnīca['vārds'] = input("Vārds: ")
# vārdnīca['uzvārds'] = input("Uzvārds: ")
# vārdnīca['vecums'] = int(input("Vecums: "))
# vārdnīca['dzīvesvieta'] = input("Dzīvesvieta: ")
# print(vārdnīca)

# Uzdevums: dota vārdnīca dict1
dict1 = {
    1: 100,
    2: 600,
    3: 465,
    4: 708,
    5: 501
}
# Izvadāt atslēgas, kurām vērtība ir lielāka par 500
for atslēga, vērtība in dict1.items():
    if vērtība > 500:
        print(atslēga)
# Uzdevums: Dota vārdnīca produkti 
produkti = {
    "Ābols": 0.7,
    "Maize": 1.5,
    "Kafija": 4.5,
    "Piens": 1.2,
    "Siers": 3.4
}
# Atrodat un izvadāt dārgāko produktu vārdnīcā
lielākā_vērt = 0.0
lielākā_prod = ""
for atslēga, vērtība in produkti.items():
    if vērtība > lielākā_vērt:
        lielākā_vērt = vērtība
        lielākā_prod = atslēga
print(f"Dārgākā prece ir {lielākā_prod} - {lielākā_vērt}€")

# Uzdevums: apvienojat divas vārdnīcas
cilv_info = {
    "Vārds": "Jānis",
    "Vecums": 18
}
cilv_atz = {
    "matemātika": 8,
    "fizika": 7,
    "programmēšana": 4
}
# 1. cikls
for atslēga, vērtība in cilv_atz.items():
    cilv_info[atslēga] = vērtība
# 2. update()
cilv_info.update(cilv_atz)
# Uzdevums: Izdzēst lietotāja ievadītu atslēgvārdu no cilv_info vārdnīcas
atslēga = input("Ievadāt atslēgu")
if atslēga in cilv_info: # Pārbauda, vai vārdnīcā ir šāda atslēga
    del cilv_info[atslēga]
    # cilv_info.pop(atslēga)
else:
    print("Atslēga neeksistē")
print(cilv_info)

# Dots saraksts ar vārdnīcām produkti
produkti = [
    {"nosaukums": "Āboli", "cena": 0.7, "daudzums": 20},
    {"nosaukums": "Piens", "cena": 1.3, "daudzums": 8},
    {"nosaukums": "Maize", "cena": 1.5, "daudzums": 12},
    {"nosaukums": "Siers", "cena": 3.4, "daudzums": 5},
]
# 1. Izvadāt informāciju par produktiem sekojošā formātā
# "Ābols maksā 0.7, pieejami 20 gab."
for produkts in produkti:
    print(f"{produkts['nosaukums']} maksā {produkts['cena']}, pieejami {produkts['daudzums']} gab.")
# 2. Izdzēšat vārdnīcas no saraksta produkti, kur daudzums > 10
for produkts in produkti:
    if produkts["daudzums"] > 10:
        produkti.pop(produkts)
