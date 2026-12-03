
class Auto:
    def __init__(self, SPZ, Znacka, Spotřeba, kapacita):
        self.SPZ = SPZ
        self.Znacka = Znacka
        self.Spotřeba = Spotřeba
        self.Kapacita = kapacita
        self.palivo = 0
        self.najezd = 0

    def natankuj(self, litry):
        if litry > self.kapacita - self.palivo:
            raise ValueError ('nelze již víc natankovat, nadrz je plna')
        self.palivo += litry

    def dojezd(self):
        return 100 * self.palivo / self.Spotřeba


    def jeď(self, km):
        if km > self.dojezd:
            raise ValueError("nelze ujet na zbytek paliva v nadrzi")
        self.najeto += km
        self.palivo -= km * self.Spotřeba / 100

    def __str__(self):
        return f"{self.Znacka} {self.spz}: {self.Spotřeba} km/100, {self.palivo}/{self.kapacita} l, {self.najeto} km"


if __name__ == "__main__":
    a = Auto ("6Z76366", "Smart ForTwo", 8.5, 90)
    print(a)
    a.natankuj(90)
    print(a)
    a.jeď(1000)
    print(a)
    a.jeď(1000)