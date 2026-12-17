# Project rules for AI agents

- Never hardcode passwords, API keys, tokens or connection strings. Read them from environment variables.
- Never use `git push --force` or `rm -rf`.
- Only install packages listed in `hooks/approved-packages.txt`.
- Use parameterized queries for all database access.
