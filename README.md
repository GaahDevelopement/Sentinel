
printf '.venv/\n__pycache__/\n' > .gitignore

cat > README.md << 'EOF' > .gitignore
# Sentinel

Monitor de atividades para Linux, em Python.

## Versão 1.0.0
- Mostra sistema, CPU e RAM
- Lista os 10 processos que mais usam RAM

## Como executar a ferramenta
    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python src/main.py
EOF > .gitignore
