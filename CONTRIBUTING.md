# Contributing to Bug Bounty Hunter

First off, **thank you** for taking the time to contribute. This project gets better with every contribution, no matter how small.

## Table of Contents
- [Code of Conduct](#code-of-conduct)
- [How to Contribute](#how-to-contribute)
- [Development Setup](#development-setup)
- [Submission Guidelines](#submission-guidelines)
- [What We Need](#what-we-need)

---

## Code of Conduct

See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). In short: be kind, be helpful, be ethical.

---

## How to Contribute

### 1. Fork & Clone
```bash
gh repo fork kapellirohith/bugbounty-hunter --clone
cd bugbounty-hunter
git checkout -b feat/your-feature-name
```

### 2. Make Your Changes
Follow the [style guide](#style-guide) below.

### 3. Test Your Changes
```bash
pip install -r requirements.txt
pytest tests/ -v
black scripts/ tools/ --line-length 120
```

### 4. Submit a Pull Request
```bash
git add .
git commit -m "feat: add your feature description"
git push origin feat/your-feature-name
# Then open a PR on GitHub
```

---

## Development Setup

```bash
# Create a virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install in development mode
pip install -r requirements.txt
pip install black flake8 pytest pytest-cov

# Run tests
pytest tests/ -v --cov=scripts --cov-report=html
```

---

## What We Need

| Priority | Type | Description |
|----------|------|-------------|
| 🔴 High | Scripts | Better JavaScript analysis automation |
| 🔴 High | Templates | Mobile app report template |
| 🟡 Med | Resources | Add public writeup links to resources/ |
| 🟡 Med | Docs | More methodology guides |
| 🟢 Low | Tests | Add test coverage for existing scripts |
| 🟢 Low | Translations | README in Hindi, Spanish, Arabic |

---

## Style Guide

### Python
- **Formatter:** Black (`black --line-length 120`)
- **Linter:** Flake8
- **Docstrings:** Google-style docstrings
- **Type hints:** Use them
- **Comments:** Explain *why*, not *what*

### Markdown
- Use ATX-style headings (`#`)
- One blank line between sections
- Tables for structured data
- Code blocks with language tags

### Commit Messages
Follow [Conventional Commits](https://www.conventionalcommits.org):
```
feat: add nuclei template auto-update
fix: handle timeout in subdomain enum
docs: add mobile security section to roadmap
refactor: simplify report generation logic
```

---

## Adding Writeups

Add public bug bounty writeups to `resources/writeups/`. Each file should have:

```markdown
## [Vulnerability Title]
**Program:** Program Name
**Severity:** Critical/High/Medium/Low
**Bounty:** $X,XXX (if disclosed)
**URL:** https://link-to-writeup
**Summary:** 1-2 sentence description of the finding.
```

Only add **publicly disclosed** writeups that the author has made public.

---

## Questions?

Open a [GitHub Discussion](https://github.com/kapellirohith/bugbounty-hunter/discussions) — we're happy to help.
