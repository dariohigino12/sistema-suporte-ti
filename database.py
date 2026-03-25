import json

ARQUIVO = "chamados.json"

def carregar_chamados():
    try:
        with open(ARQUIVO, "r") as f:
            return json.load(f)
    except:
        return []

def salvar_chamados(chamados):
    with open(ARQUIVO, "w") as f:
        json.dump(chamados, f, indent=4)