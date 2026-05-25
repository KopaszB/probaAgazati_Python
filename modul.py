class Film:
    def __init__(self, cim, ev, perc):
        self.cim = cim
        self.ev = ev
        self.perc = perc
    def ideje(self):
        if self.ev>2000:
            return "új"
        else:
            return "régi"
    def hanySzo(self):
        cimSzavak = self.cim.strip().split()
        return len(cimSzavak)
    def vanIdo(self, ido):
        if ido>=self.perc:
            return f"{ido} perc alatt megnézhető a film"
        else:
            return f"{ido} perc alatt nem nézhető meg a film"