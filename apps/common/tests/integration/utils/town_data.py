from apps.common.models import Country, State, City, Town

def town_data():
    country = Country.objects.create(
        name="Testlandia",
        full_name="República de Testlandia",
        iso_alpha_2="TL",
        iso_alpha_3="TST",
        iso_numeric="999"
    )

    state = State.objects.create(
        name="Estado Test",
        full_name="Provincia Test",
        iso_alpha_2="ET",
        iso_numeric="999",
        country=country
    )

    city = City.objects.create(
        name="Ciudad Test",
        full_name="Ciudad Test Completa",
        iso_alpha_2="CT",
        category="CI",
        state=state
    )

    return Town.objects.create(
        name="Barrio Test",
        code="1234",
        city=city
    )
