class Jaarpas:
    pas_id: str
    houder: str
    aanwezige_personen: int
    aantal_keer_gebruikt: int

    def __init__(self, pas_id: str, houder: str) -> None:
        self.pas_id = pas_id
        self.houder = houder
        self.aanwezige_personen = 0
        self.aantal_keer_gebruikt = 0

    def ga_binnen(self, aantal_personen: int = 1) -> bool:
        if aantal_personen <= 0:
            return False
        self.aanwezige_personen += aantal_personen
        self.aantal_keer_gebruikt += aantal_personen
        return True

    def ga_buiten(self, aantal_personen: int = 1) -> bool:
        if aantal_personen <= 0 or aantal_personen > self.aanwezige_personen:
            return False
        self.aanwezige_personen -= aantal_personen
        return True

    def __repr__(self) -> str:
        return f"Jaarpas({self.pas_id!r}, {self.houder!r}, binnen={self.aanwezige_personen}, gebruikt={self.aantal_keer_gebruikt})"