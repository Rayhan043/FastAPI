# Alembic

Set a JWT signing key in the environment before starting the application. For
PowerShell, generate a fresh key for the current shell:

```powershell
$env:SECRET_KEY = python -c "import secrets; print(secrets.token_hex(32))"
```
