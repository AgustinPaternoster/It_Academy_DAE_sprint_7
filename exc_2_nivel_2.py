# process_and_parse_records()
# parse_assurance_levels()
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
        self.customers_db = []

    def _process_and_parse_records(self, raw_data):
        for customer in raw_data:
            self._parse_assurance_levels(customer)
            customer["precio"] = self._calculate_price(customer["preu_base"],customer["edat"])
            self.customers_db.append(customer)
        
    def _parse_assurance_levels(self, customer):
        customer["categoria"] = self.insurance_levels[customer["codi"]]["categoria"]
        customer["preu_base"] = self.insurance_levels[customer["codi"]]["preu_base"]
        customer["fraude"] = self.insurance_levels[customer["codi"]]["fraude"]

    def _calculate_price(self, base_price, age) -> float:
        return round(base_price * (1 + age/100),2)

    def _show_data(self):
        df = pd.DataFrame(self.customers_db).sort_values(by=["fraude","precio"], ascending=False)
        # display(df_sorted) // corregir cuando se cargue notebooks
        print(df.to_string(index=False))

    def _show_analisis(self):
        df = pd.DataFrame(self.customers_db)
        print("#####   ANALISIS   ###")
        print("### MAYOR PROBABLIDAD DE FRAUDE ###")
        print(df[df["fraude"] == df["fraude"].max()])
        print("------------------------------------------------------------")
        print("### PRECIO FINAL MAS ALTO ###")
        print(df[df["precio"] == df["precio"].max()])
        print("------------------------------------------------------------")
        print("### PRIORITARIO A REVISAR ###")
        high_risk = df[df["codi"] == 3]
        print(high_risk[high_risk["precio"] == high_risk["precio"].max()])
        
    def main(self, raw_data):
        self._process_and_parse_records(raw_data)
        self._show_data()
        self._show_analisis()


    insurance_levels = {
                        0: {"categoria": "Baix risc", "preu_base": 120, "fraude": 0.01},
                        1: {"categoria": "Risc mitjà", "preu_base": 200, "fraude": 0.05},
                        2: {"categoria": "Risc alt", "preu_base": 350, "fraude": 0.15},
                        3: {"categoria": "Risc crític", "preu_base": 500, "fraude": 0.30}
                    }    

app = assurance_app()
app.main(clients)