# CV screening demo

A small, readable Python demo that turns plain-text CVs into a ranked first-pass shortlist.

- No LLM calls, no network access, no external dependencies.
- The candidates are fictional.
- The output is a first pass for a human, not a hiring decision.

## Run it

```bash
python3 screen_demo.py
```

This prints a ranked shortlist and writes `shortlist.csv`.

## What it does

- Extracts years of experience with a simple regex.
- Matches must-have and nice-to-have skills from a fixed brief.
- Scores candidates and flags missing must-haves.
- Sorts by score.

## What it is not

Not an ATS, not a background check, not a hiring decision. It does not verify facts in a CV.

## Want the packaged version?

The full **CV Screening Starter Kit** adds a configurable job brief, sample CVs, a two-page quick-start guide, optional LLM prompt templates and a data-protection checklist:

https://vicmuchina.github.io/victor-muchina-services/cv-screening-kit.html

## License

MIT for the code. The sample CVs are fictional.
