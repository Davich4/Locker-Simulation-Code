import json

ARQUIVO_CONFIG = "config.json"

def carregar_configuracoes() -> dict:
    """Carrega as configurações do arquivo JSON ou cria um padrão."""
    try:
        with open(ARQUIVO_CONFIG, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        config_padrao = {"P": 10, "M": 5, "G": 3}
        salvar_configuracoes(config_padrao)
        return config_padrao

def salvar_configuracoes(config: dict) -> None:
    """Salva as configurações no arquivo JSON."""
    with open(ARQUIVO_CONFIG, "w", encoding="utf-8") as arquivo:
        json.dump(config, arquivo, indent=4)


# ARQUIVO_RETIRADAS = "historico_retiradas.json"

# def salvar_recibo_json(dados: dict) -> None:
#     """Salva um novo registro de retirada no histórico JSON."""
#     try:
#         with open(ARQUIVO_RETIRADAS, "r", encoding="utf-8") as f:
#             historico = json.load(f)
#     except FileNotFoundError:
#         historico = []

#     historico.append(dados)

#     with open(ARQUIVO_RETIRADAS, "w", encoding="utf-8") as f:
#         json.dump(historico, f, indent=4)

# def buscar_recibo_por_senha(senha: str) -> dict | None:
#     """Busca um recibo no histórico com base na senha."""
#     try:
#         with open(ARQUIVO_RETIRADAS, "r", encoding="utf-8") as f:
#             historico = json.load(f)
#        return None
