# Contributing Guide

## Code Standards
- Keep extract, transform, and load functions modular inside src/.
- Add pytest coverage in 	ests/ for every new transformation rule.
- Run uff check src/ tests/ before opening a pull request.

## Security
- Never commit .env or generated database files under data/output/.
