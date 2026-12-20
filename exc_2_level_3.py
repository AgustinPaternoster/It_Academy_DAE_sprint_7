import pandas as pd

# load_extract_matches(path)
# process_matches()
# extract_matches()
# extract_score()
# calculate_match_values()
# calculate_points()
# data_analis()
# main(path)

PATH = "./historic partits.txt"
GF = "goles_favor"
GC = "goles_contra"
GA = "ganados"
EM = "empatados"
PE = "perdidos"
PU = "puntos"


class matches_app:
    def __init__(self):
        self.raw_matches = []
        self.clean_matches = []
        self.standings = {}

    def _load_extract_matches(self, path):
        with open(path, encoding='utf-8') as f:
            raw_data = f.read()
        self.raw_matches = raw_data.split('\n')
        for x in self.raw_matches:
            if len(x) < 1:
                self.raw_matches.pop(self.raw_matches.index(x))
            
    
    def _process_matches(self):
        for match in self.raw_matches:
            self.clean_matches.append(self._clean_matches(match))
        for match in self.clean_matches:
            self._calculate_results(match)


    def _clean_matches(self, match) -> dict:
        clean_match = {}
        match_tmp = match.split('-')
        for team in match_tmp:
            team, score = self._extract_score(team)
            clean_match[team] = int(score)
        return clean_match
        
    def _extract_score(self, team_raw) ->tuple[str,int]:
        score = 0
        team = ""
        team_score = team_raw.split()
        for x in team_score:
            if x.isnumeric():
                score = x
                team_score.pop(team_score.index(x))
        team = " ".join(team_score)
        return team, score
    
    def _calculate_results(self,match):
        home, away = tuple(match.items())
        entry_home = self.standings.setdefault(home[0], {GF:0, GC:0, GA:0, EM:0, PE:0, PU:0})
        entry_away = self.standings.setdefault(away[0], {GF:0, GC:0, GA:0, EM:0, PE:0, PU:0})
        #goles
        entry_home[GF] += home[1]
        entry_away[GC] += home[1]
        entry_home[GC] += away[1]
        entry_away[GF] += away[1]
        #partidos
        if home[1] < away[1]:
            entry_home[PE] += 1 
            entry_away[GA] += 1
        elif home[1] > away[1]:
            entry_home[GA] += 1
            entry_away[PE] += 1
        elif home[1] == away[1]:
            entry_home[EM] += 1
            entry_away[EM] += 1
         
    def _calculate_points(self):
        for team, stats in self.standings.items():
            self.standings[team][PU] = (stats[GA] * 3) + stats[EM]
    
    def _show_standings(self):
        df = pd.DataFrame.from_dict(self.standings, orient="index").sort_values(by=[PU,GF],ascending=False)
        print(df)
    
    def _data_analisis(self):
        df = pd.DataFrame.from_dict(self.standings, orient="index").sort_values(by=[PU,GF],ascending=False)
        print("###### ANALISIS ######")
        print("###   EQUIPO MAS GOLEADOR   ###")
        print(df[df[GF] == df[GF].max()])
        print("---------------------------------------------------")
        print("###   EQUIPO MAS GOLEADO   ###")
        print(df[df[GC] == df[GC].max()])
        print("---------------------------------------------------")
        print("###   CLASIFICACION FINAL   ###")
        for x in range(len(df) - 1):
            print(f"{x + 1}. {df.index[x]}")

    def main(self,path):
        self._load_extract_matches(path)
        self._process_matches()
        self._calculate_points()
        self._show_standings()
        self._data_analisis()
        return self.standings
    
app = matches_app()
a = app.main(PATH)
# print(a['FC Barcelona'])
# print(a)

    

        

