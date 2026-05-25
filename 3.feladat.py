from modul import Film

filmAdat = input('Add meg egy film adatait pontosvesszővel elválasztva:')
darabol = filmAdat.strip().split(';')

egyFilm = Film(darabol[0], int(darabol[1]), int(darabol[2]))    #példányosítás

print(f"Címe: {egyFilm.cim}")
print(f"Kiadási éve: {egyFilm.ev}")
print(f"Hossza: {egyFilm.perc} perc")
print(f"A film: {egyFilm.ideje()}")
print(f"A film címe {egyFilm.hanySzo()} szóból áll.")
percemVan = int(input('Mennyi perced van: '))
print(egyFilm.vanIdo(percemVan))