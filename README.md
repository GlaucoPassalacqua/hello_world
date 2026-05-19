# Hello World Codex

Mini progetto per imparare un flusso di lavoro professionale con Codex, Git e GitHub.

## Obiettivo

Questo repository serve come esercizio pratico per:

- scrivere una piccola funzionalita verificabile;
- eseguire test automatici;
- creare commit chiari;
- pubblicare una branch su GitHub;
- aprire una Pull Request.

## Struttura

```text
src/
  hello_world/
    __init__.py
    greeting.py
tests/
  test_greeting.py
```

## Esecuzione locale

Con Python installato:

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests
python -m hello_world
```

Nel workspace Codex, se Python non e nel PATH, si puo usare il runtime bundle:

```powershell
$env:PYTHONPATH = "src"
& "C:\Users\Utente\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" -m unittest discover -s tests
```

## Flusso Git consigliato

```powershell
git init -b main
git add .
git commit -m "Create hello world learning project"
git switch -c codex/hello-world
git push -u origin codex/hello-world
```

Poi aprire una Pull Request da `codex/hello-world` verso `main`.
