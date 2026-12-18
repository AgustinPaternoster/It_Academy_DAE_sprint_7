# process_records()
# extrac_and_parse_records()
# assign_assurance_levels()
# calculate_price()
# show_data()
# show_analisis()
# main()

import pandas as pd

clients = [
    {"nom": "Ana", "edat": 42, "codi": 0},
    {"nom": "Carlos", "edat": 30, "codi": 2},
    {"nom": "Isabel", "edat": 55, "codi": 3},
    {"nom": "Jorge", "edat": 40, "codi": 1},
    {"nom": "Marta", "edat": 28, "codi": 0}
]

class assurance_app:
    def __init__(self):
        self.customers_db: []

    def process_records(self, raw_data):
        for customer in raw_data:
            print(customer)

    insurance_levels = {
                        0: {"categoria": "Baix risc", "preu_base": 120, "fraude": 0.01},
                        1: {"categoria": "Risc mitjà", "preu_base": 200, "fraude": 0.05},
                        2: {"categoria": "Risc alt", "preu_base": 350, "fraude": 0.15},
                        3: {"categoria": "Risc crític", "preu_base": 500, "fraude": 0.30}
                    }    


