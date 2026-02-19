# GrantFinder AI

A lightweight app to help students discover relevant grants and auto-generate application drafts using AI-style generation logic.

## Features

- Profile-based grant matching (major, GPA, income, citizenship, interests)
- Ranked recommendations with transparent match scores
- Automatic draft generation for:
  - personal statement
  - impact statement
  - resume bullets

## Run the app

```bash
python -m http.server 8000
```

Open http://localhost:8000 and submit the form.

## Run tests

```bash
python -m unittest discover -s tests
```
