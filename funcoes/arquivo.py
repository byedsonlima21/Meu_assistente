import json, datetime, re

def arquivoExiste(nome):
    try:
        arquivo = open(nome, 'r')
        arquivo.close()
        return True
    except FileNotFoundError:
        return False


def criar_arquivo(nome):
    try:
        with open(nome, 'w', encoding='utf-8') as arquivo:
            json.dump([], arquivo, ensure_ascii=False, indent=4)
        return True
    except OSError as erro:
        print(f"Houve um erro na criação do arquivo: {erro}")
        return False


def lerArquivo(nome):
    try:
        with open(nome, 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)

            if not dados:
                print("Arquivo vazio")
                return

            for item in dados:
                valor = (f"{item['valor']:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
                data = datetime.datetime.now().strptime(item['data'], "%d-%m-%Y %H:%M").strftime("%d/%m/%Y %H:%M")

                print(
                    f"[{item['id']}] {data} | {item['cartao']} | "
                    f"{item['descricao']} | R$ {valor}"
                )

    except FileNotFoundError:
        print("Não encontramos o arquivo")
    except json.JSONDecodeError:
        print("O arquivo JSON está vazio ou corrompido.")


def converter_moeda(valor):
    valor = valor.strip().removeprefix("R$").strip()

    # formato brasileiro: 1500 | 1.500 | 1500,50 | 1.500,50
    if re.fullmatch(r"(\d+|\d{1,3}(\.\d{3})+)(,\d{1,2})?", valor):
        valor = valor.replace(".", "").replace(",", ".")
    # ponto como decimal: 1500.50 | 1.5
    elif not re.fullmatch(r"\d+\.\d{1,2}", valor):
        raise ValueError

    numero = float(valor)
    if numero <= 0:
        raise ValueError
    return numero


def editar_registro(nome, id_registro, novo_cartao=None, nova_descricao=None, novo_valor=None):
    if not novo_cartao and not nova_descricao and novo_valor is None:
        print("Nenhuma alteração foi informada.")
        return False

    try:
        with open(nome, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
    except FileNotFoundError:
        print("Arquivo não encontrado.")
        return False
    except json.JSONDecodeError:
        print("O arquivo JSON está vazio ou corrompido.")
        return False

    encontrado = False
    for item in dados:
        if item["id"] == id_registro:
            if novo_cartao:
                item["cartao"] = novo_cartao
            if nova_descricao:
                item["descricao"] = nova_descricao
            if novo_valor is not None:
                item["valor"] = novo_valor
            encontrado = True
            break

    if not encontrado:
        print(f"Registro com ID {id_registro} não encontrado.")
        return False

    try:
        with open(nome, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=4)
        print(f"Registro [{id_registro}] atualizado com sucesso!")
        return True
    except OSError as erro:
        print(f"Erro ao salvar no arquivo JSON: {erro}")
        return False

def remover_item(nome, id_alvo):
    try:
        with open(nome, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
    except FileNotFoundError:
        print("Arquivo não encontrado.")
        return False
    except json.JSONDecodeError:
        print("O arquivo JSON está vazio ou corrompido.")
        return False

    encontrado = False
    for item in dados:
        if item["id"] == id_alvo:
            dados.remove(item)
            encontrado = True
            break

    if not encontrado:
        print(f"Registro com ID {id_alvo} não encontrado.")
        return False

    try:
        with open(nome, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=4)
        print(f"Registro [{id_alvo}] removido com sucesso!")
        return True
    except OSError as erro:
        print(f"Erro ao salvar no arquivo JSON: {erro}")
        return False