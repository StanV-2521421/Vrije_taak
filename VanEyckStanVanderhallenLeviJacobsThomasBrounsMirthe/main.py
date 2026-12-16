from dagpas import Dagticket
from jaarpas import Jaarpas
from multipass import MultiPas
from pretpark import Pretpark


def main() -> None:
    park: Pretpark = Pretpark("Plopsa Demo")

    dt1: Dagticket = Dagticket("DT-001")
    jp1: Jaarpas = Jaarpas("JP-001", "Jan Peeters")
    mp1: MultiPas = MultiPas("MP-001", totaal_beurten=10)

    park.registreer_dagticket(dt1)
    park.registreer_jaarpas(jp1)
    park.registreer_multipas(mp1)

    # Dagticket: binnen, buiten, en daarna niet meer opnieuw binnen mogen
    park.binnen_met_dagticket(dt1)
    park.buiten_met_dagticket(dt1)
    opnieuw_binnen: bool = park.binnen_met_dagticket(dt1)
    print(f"Dagticket opnieuw binnen na verlaten gelukt? {opnieuw_binnen}")

    # Jaarpas: binnen en onbeperkt terug binnen
    park.binnen_met_jaarpas(jp1, 1)
    park.buiten_met_jaarpas(jp1, 1)
    park.binnen_met_jaarpas(jp1, 1)

    # MultiPas (10 beurten): 5 vrienden binnen (5 beurten verbruikt), 2 gaan buiten,
    # 1 komt terug binnen (geen nieuwe beurt), 1 extra vriend komt binnen (wél nieuwe beurt)
    park.binnen_met_multipas(mp1, aantal_personen=5)
    park.buiten_met_multipas(mp1, aantal_personen=2)

    # Controle 1: één van de twee vertrokken vrienden komt terug.
    saldo_voor = mp1.resterende_beurten
    gelukt = park.binnen_met_multipas(
        mp1, aantal_personen=1, is_terugkeer=True
    )
    print(f"Geldige terugkeer gelukt? {gelukt}")
    print(f"Resterende beurten: {saldo_voor} -> {mp1.resterende_beurten}")

    # Controle 2: er staat nog één vriend buiten, maar twee proberen terug te komen.
    bezoekers_voor = park.huidige_bezoekers
    gelukt = park.binnen_met_multipas(
        mp1, aantal_personen=2, is_terugkeer=True
    )
    print(f"Ongeldige terugkeer gelukt? {gelukt}")
    print(f"Bezoekers in het park: {bezoekers_voor} -> {park.huidige_bezoekers}")

    # Eén extra vriend komt voor het eerst binnen en verbruikt een beurt.
    park.binnen_met_multipas(mp1, aantal_personen=1)

    print()
    park.toon_overzicht()


if __name__ == "__main__":
    main()