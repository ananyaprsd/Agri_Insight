import re

def parse_states(question):
    # simple heuristic: look for known state names in the question (case-insensitive)
    states = re.findall(r'Kerala|TamilNadu|Tamil Nadu|Kerala', question, flags=re.I)
    states = [s.replace(' ', '').title().replace('Tamilnadu','TamilNadu') for s in states]
    return list(dict.fromkeys(states))

def parse_years(question):
    # look for "last N years" or explicit years
    m = re.search(r'last\s+(\d+)\s+years', question, flags=re.I)
    if m:
        n = int(m.group(1))
        # use latest sample year 2023 in demo data
        return [2023 - (n-1), 2023]
    years = re.findall(r'(20\d{2})', question)
    if years:
        years = list(map(int, years))
        return [min(years), max(years)]
    return [2018, 2023]
