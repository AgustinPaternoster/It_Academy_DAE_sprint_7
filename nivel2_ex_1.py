# process_records()
# extrac_and_parse_records()
    # symptoms_parse()
# assign_risk_level()
# calculate_risk()
# show_data()
# main()


#

import pandas as pd

nivells_risc = { 
    "fiebre_alta": 3, 
    "dificultad_respirar": 5, 
    "dolor_pecho": 4, 
    "tos": 1, 
    "fatiga": 1, 
    "dolor_cabeza": 1 
} 

pacients = [ 
    "Maria|45|tos, Fiebre Alta, dolor_pecho", 
    "Luis|33|dolor_cabeza,faTiga", 
    "Sara|67|fiebre alta, dificultad RESPIRAR, tos", 
    "Jordi|52|fatiga , tos", 
    "Anna|29|fiebre alta,dolor_cabeza" 
]

class risk_managment_app():
    def __init__(self):
        self.patients = []
            
    def _process_records(self, raw_data):
        for patient in raw_data:
            record = [x.strip() for x in patient.split('|')]
            self._extrac_and_parse_records(record)

    def _extrac_and_parse_records(self, record):
        patient = {}
        patient["name"] = record[0]
        patient["age"] = record[1]
        patient["symptoms"] = self._assign_risk_level(record[2])
        patient["total_risk_level"] = self._calculate_risk(patient["symptoms"])
        self.patients.append(patient)

    def _assign_risk_level(self, symptoms) -> dict:
        raw_symptoms = [x.lower().strip() for x in symptoms.split(',')]    
        clean_sympoms = {}
        for x in raw_symptoms:
            if len(x.split()) > 1:
                tmp = x.split()
                x = "_".join(tmp)
            clean_sympoms[x] = self.risk_levels[x]
        return clean_sympoms
    
    def _calculate_risk(self, symptoms) -> int:
        total_risk = 0
        for symp , risk in symptoms.items():
            total_risk += risk
        return total_risk
    
    def _show_data(self):
        df = pd.DataFrame(self.patients)
        print(df.sort_values(by=["total_risk_level"],ascending=False))
    
    def main(self, data):
        self._process_records(data)
        self._show_data()
        

    risk_levels = { 
                    "fiebre_alta": 3, 
                    "dificultad_respirar": 5, 
                    "dolor_pecho": 4, 
                    "tos": 1, 
                    "fatiga": 1, 
                    "dolor_cabeza": 1 
                } 

            


app = risk_managment_app()
app.main(pacients)


