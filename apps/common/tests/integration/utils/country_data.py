from faker import Faker

fake = Faker()

def country_data():
    return {
        "id": fake.random_int(min=1, max=99),
        "name": fake.country(),
        "full_name": fake.name(),
        "iso_alpha_2": fake.country_code(representation="alpha-2"),
        "iso_alpha_3": fake.country_code(representation="alpha-3"),
        "iso_numeric": str(fake.random_int(min=1, max=999)).zfill(3),
    }
    
    
    
