# Contributing

Thank you for contributing to **repo-architecture-mindmap-skill**!

## Local Setup & Testing
```bash
pip install -r requirements.txt
python -m unittest discover -s tests -v
```

## Adding a New Public Example
```bash
python skills/repo-architecture-mindmap/scripts/analyze_repo_and_render.py \
  --repo "https://github.com/<owner>/<public-repo>" \
  --output "examples/<repo>-review"
```