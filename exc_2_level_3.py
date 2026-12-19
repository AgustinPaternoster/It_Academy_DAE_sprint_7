import pandas as pd

# load_extract_matches(path)
# process_matches()
# extract_matches()
# extract_score()
# calculate_match_values()
# main(path)

PATH = "./historic partits.txt"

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

    
    def _clean_matches(self, match) -> dict:
        clean_match = {}
        match_tmp = match.split('-')
        for team in match_tmp:
            team, score = self._extract_score(team)
            clean_match[team] = score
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
    
    def main(self,path):
        self._load_extract_matches(path)
        self._process_matches()
        print(self.clean_matches)

app = matches_app()
app.main(PATH)

    

        

