from dagpas import Dagticket
from jaarpas import Jaarpas
from multipass import MultiPas


class Pretpark:
    naam: str
    dagtickets: list[Dagticket]
    jaarpassen: list[Jaarpas]
    multipassen: list[MultiPas]
    huidige_bezoekers: int

    def __init__(self, naam: str) -> None:
        self.naam = naam
        self.dagtickets = []
        self.jaarpassen = []
        self.multipassen = []
        self.huidige_bezoekers = 0

    def registreer_dagticket(self, ticket: Dagticket) -> None:
        self.dagtickets.append(ticket)

    def registreer_jaarpas(self, pas: Jaarpas) -> None:
        self.jaarpassen.append(pas)

    def registreer_multipas(self, pas: MultiPas) -> None:
        self.multipassen.append(pas)

    def binnen_met_dagticket(self, ticket: Dagticket) -> bool:
        if ticket.ga_binnen():
            self.huidige_bezoekers += 1
            return True
        return False

    def buiten_met_dagticket(self, ticket: Dagticket) -> bool:
        if ticket.ga_buiten():
            self.huidige_bezoekers -= 1
            return True
        return False

    def binnen_met_jaarpas(self, pas: Jaarpas, aantal_personen: int = 1) -> bool:
        if pas.ga_binnen(aantal_personen):
            self.huidige_bezoekers += aantal_personen
            return True
        return False

    def buiten_met_jaarpas(self, pas: Jaarpas, aantal_personen: int = 1) -> bool:
        if pas.ga_buiten(aantal_personen):
            self.huidige_bezoekers -= aantal_personen
            return True
        return False

    def binnen_met_multipas(self, pas: MultiPas, aantal_personen: int = 1, is_terugkeer: bool = False) -> bool:
        if pas.ga_binnen(aantal_personen=aantal_personen, is_terugkeer=is_terugkeer):
            self.huidige_bezoekers += aantal_personen
            return True
        return False

    def buiten_met_multipas(self, pas: MultiPas, aantal_personen: int = 1) -> bool:
        if pas.ga_buiten(aantal_personen):
            self.huidige_bezoekers -= aantal_personen
            return True
        return False

    def __repr__(self) -> str:
        return f"Pretpark({self.naam!r}, bezoekers={self.huidige_bezoekers})"

    def toon_overzicht(self) -> None:
        print(f"=== {self.naam} ===")
        print(f"Huidig aantal bezoekers in het park: {self.huidige_bezoekers}")
        print("\nGebruik per dagticket:")
        for t in self.dagtickets:
            print(f"  - {t}")
        print("\nGebruik per jaarpas:")
        for j in self.jaarpassen:
            print(f"  - {j}")
        print("\nGebruik per multipas:")
        for m in self.multipassen:
            print(f"  - {m}")