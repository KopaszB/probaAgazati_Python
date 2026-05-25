szam1, szam2 = map(int, input('Adj meg két számot szóközzel:').split())
if szam1==szam2:
    print(f"A két szám egyenlő ( {szam1} )!")
elif szam1>szam2:
    print(f"Az első szám nagyobb ( {szam1} )!")
else:
    print(f"A második szám nagyobb ( {szam2} )!")