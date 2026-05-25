#a:
olimpia = []
with open("olimpia.txt","r",encoding="utf-8") as fajl:
    fajl.readline()
    for sor in fajl:
        darabol = sor.strip().split()
        olimpia.append(darabol)
        print(f"{darabol[0]} {darabol[1]} {darabol[2]} {darabol[3]}")

#b:
uszasDb = 0
for adat in olimpia:
    if adat[2]=="uszas":
        uszasDb+=1
print(f"Az uszas sportágban ennyi eredmény volt: {uszasDb}")
#c:
egyeniDb = 0
for adat in olimpia:
    if adat[1]=="1":
        egyeniDb+=1
print(f"Egyéni sportban ennyi eredmény volt: {egyeniDb}")
#d:
sportagNeve = input('Add meg egy sportág nevét: ')
for adat in olimpia:
    if adat[2] == sportagNeve:
        print(f"{adat[0]}. helyezés : {adat[3]}")