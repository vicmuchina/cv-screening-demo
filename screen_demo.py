#!/usr/bin/env python3
"""Tiny illustrative CV screening demo using fictional candidates.
Not an LLM; shows the kind of structured shortlist a pilot produces."""
import csv, re, os

BRIEF = {
    'role': 'Junior Python Automation Engineer',
    'must_have': ['python', 'api', 'sql', 'git'],
    'nice_to_have': ['openai', 'llm', 'docker', 'linux'],
    'min_years': 1,
    'max_years': 3,
}

CANDIDATES = [
    {
        'name': 'Candidate A (fictional)',
        'email': 'candidate.a@example.com',
        'cv': '''2 years experience building Python automation and API integrations.
Skills: Python, REST APIs, SQL, Git, OpenAI API, Linux, Docker.
Built invoice extraction and email-to-sheet workflows; wrote tests and handover notes.
BSc Computer Science, 2024.''',
    },
    {
        'name': 'Candidate B (fictional)',
        'email': 'candidate.b@example.com',
        'cv': '''4 years experience as a PHP/WordPress developer.
Skills: PHP, HTML, CSS, JavaScript, WordPress, some Python, Git.
Maintained websites and small scripts; limited API integration experience.
Diploma in IT, 2020.''',
    },
    {
        'name': 'Candidate C (fictional)',
        'email': 'candidate.c@example.com',
        'cv': '''1 year experience as a data analyst.
Skills: Python, SQL, Excel, data cleaning, basic APIs.
Built reports and dashboards; no production automation experience yet.
BSc Statistics, 2025.''',
    },
]

def extract_years(text):
    m = re.search(r'(\d+)\s*\+?\s*years?', text, re.I)
    return int(m.group(1)) if m else 0

def extract_skills(text, skills):
    low = text.lower()
    return [s for s in skills if s.lower() in low]

def score_candidate(c):
    text = c['cv']
    years = extract_years(text)
    must = extract_skills(text, BRIEF['must_have'])
    nice = extract_skills(text, BRIEF['nice_to_have'])
    score = 0
    score += 20 * len(must)
    score += 5 * len(nice)
    if BRIEF['min_years'] <= years <= BRIEF['max_years']:
        score += 20
    elif years > 0:
        score += 5
    # simple penalty for overqualification vs the brief
    if years > BRIEF['max_years'] + 1:
        score -= 10
    return {
        'name': c['name'],
        'email': c['email'],
        'years_experience': years,
        'must_have_matched': ', '.join(must),
        'nice_to_have_matched': ', '.join(nice),
        'score': max(0, min(100, score)),
        'review_flag': 'Yes' if len(must) < len(BRIEF['must_have']) else 'No',
    }

def main():
    rows = [score_candidate(c) for c in CANDIDATES]
    rows.sort(key=lambda r: r['score'], reverse=True)
    out = os.path.join(os.path.dirname(__file__), 'shortlist.csv')
    with open(out, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    print('Job brief:', BRIEF['role'])
    print('Must-have:', ', '.join(BRIEF['must_have']))
    print('Ranked shortlist (fictional demo):')
    for i, r in enumerate(rows, 1):
        print(f"{i}. {r['name']} — score {r['score']} — {r['years_experience']} yrs — must-have: {r['must_have_matched'] or 'none'} — review: {r['review_flag']}")
    print('Wrote', out)

if __name__ == '__main__':
    main()
