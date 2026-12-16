class Dagticket:
    ticket_id: str
    gebruikt_voor_binnenkomst: bool
    binnen_in_park: bool
    aantal_keer_gebruikt: int

    def __init__(self, ticket_id: str) -> None:
        self.ticket_id = ticket_id
        self.gebruikt_voor_binnenkomst = False
        self.binnen_in_park = False
        self.aantal_keer_gebruikt = 0

    def ga_binnen(self) -> bool:
        if self.binnen_in_park:
            return False
        if self.gebruikt_voor_binnenkomst:
            # Met een dagticket mag je na verlaten niet opnieuw binnen
            return False
        self.gebruikt_voor_binnenkomst = True
        self.binnen_in_park = True
        self.aantal_keer_gebruikt += 1
        return True

    def ga_buiten(self) -> bool:
        if not self.binnen_in_park:
            return False
        self.binnen_in_park = False
        return True

    def __repr__(self) -> str:
        return f"Dagticket({self.ticket_id!r}, binnen={self.binnen_in_park}, gebruikt={self.aantal_keer_gebruikt})"