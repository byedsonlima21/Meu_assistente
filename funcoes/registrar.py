import json

def registrar_gasto(nome, cartao, descricao, gasto, data):
    try:
        with open(nome,"r", encoding='utf-8') as arquivo:
            try:
                dados = json.load(arquivo)
            except json.JSONDecodeError:
                dados = []

    except FileNotFoundError:
        print("Arquivo não encontrado")
        return

    novo_id = max((item['id'] for item in dados), default=0) +1

    novo_registro = {
        "id": novo_id,
        "cartao": cartao,
        "descricao": descricao,
        "valor": gasto,
        "data": data
    }

    dados.append(novo_registro)

    try:
        with open(nome, 'w', encoding='utf-8') as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=4)
    except OSError as erro:
        print(f"Erro ao salvar no arquivo JSON: {erro}")