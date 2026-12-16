from datetime import date


class MultiPas:
    pas_id: str
    resterende_beurten: int
    aanwezige_personen: int
    aantal_keer_gebruikt: int

    def __init__(self, pas_id: str, totaal_beurten: int) -> None:
        self.pas_id = pas_id
        self.resterende_beurten = totaal_beurten
        self.aanwezige_personen = 0
        self.aantal_keer_gebruikt = 0
        self._terugkeerdatum = date.today()
        self._aantal_mag_terugkeren = 0

    def ga_binnen(self, aantal_personen: int = 1, is_terugkeer: bool = False) -> bool:
        if aantal_personen <= 0:
            return False

        if is_terugkeer:
            if self._terugkeerdatum != date.today():
                return False
            if aantal_personen > self._aantal_mag_terugkeren:
                return False
            self._aantal_mag_terugkeren -= aantal_personen
            self.aanwezige_personen += aantal_personen
            return True

        if self.resterende_beurten < aantal_personen:
            return False

        self.resterende_beurten -= aantal_personen
        self.aanwezige_personen += aantal_personen
        self.aantal_keer_gebruikt += aantal_personen
        return True

    def ga_buiten(self, aantal_personen: int = 1) -> bool:
        if aantal_personen <= 0 or aantal_personen > self.aanwezige_personen:
            return False
        vandaag = date.today()
        if self._terugkeerdatum != vandaag:
            self._terugkeerdatum = vandaag
            self._aantal_mag_terugkeren = 0

        self._aantal_mag_terugkeren += aantal_personen
        self.aanwezige_personen -= aantal_personen
        return True

    def __repr__(self) -> str:
        return f"MultiPas({self.pas_id!r}, rest={self.resterende_beurten}, binnen={self.aanwezige_personen}, gebruikt={self.aantal_keer_gebruikt})"
