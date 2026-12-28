#from funcoes.arquivo import arquivoExiste, criar_arquivo, lerArquivo, converter_moeda, editar_registro, remover_item
from funcoes.arquivo import *
from funcoes.menu import *
from funcoes.registrar import registrar_gasto
from rich.console import Console
import time, datetime

console = Console(highlight=False)

registros_cartao = 'registros_cartao.json'

if not arquivoExiste(registros_cartao):
    criar_arquivo(registros_cartao)


while True:
    menu()

    try:
        usuario = int(input("Escolha sua opção: "))
    except ValueError:
        console.print("Você deve selecionar uma das opções listadas")
        continue

    print()
    if usuario == 1:
        cabecalho("ADICIONE UM NOVO REGISTRO")

        cartao = input("Nome do cartão que você quer registrar? ").title().strip()
        descricao = input("Descrição da compra: ").title().strip()

        if not cartao or not descricao:
            console.print("Cartão e descrição são obrigatórios.")
            continue

        try:
            gasto = converter_moeda(input("Digite o seu gasto: R$"))
        except ValueError:
            console.print("Valor inválido. Digite apenas números")
            continue

        data = datetime.datetime.now().strftime("%d-%m-%Y %H:%M")
        registrar_gasto(registros_cartao, cartao, descricao, gasto, data)

    elif usuario == 2:
        cabecalho("LISTANDO REGISTROS")

        lerArquivo(registros_cartao)
        time.sleep(0.7)

    elif usuario == 3:
        cabecalho("EDITAR REGISTRO")
        lerArquivo(registros_cartao)

        try:
            id_alvo = int(input("\nDigite o ID do registro que deseja editar: "))
        except ValueError:
            console.print("ID inválido! Digite apenas números.")
            continue

        console.print("Deixe em branco e aperte Enter para manter o valor atual.")
        novo_cartao = input("Novo nome do cartão: ").title().strip() or None
        nova_descricao = input("Nova descrição: ").title().strip() or None
        valor_str = input("Novo valor: R$").strip()

        novo_valor = None
        if valor_str:
            try:
                novo_valor = converter_moeda(valor_str)
            except ValueError:
                console.print("Valor inválido! Edição cancelada.")
                continue

        editar_registro(registros_cartao, id_alvo, novo_cartao, nova_descricao, novo_valor,)

    elif usuario == 4:
        cabecalho("REMOVER UM REGISTRO")
        lerArquivo(registros_cartao)

        try:
            id_alvo = int(input("\nDigite o ID do registro que deseja remover: "))
        except ValueError:
            console.print("ID inválido! Digite apenas números.")
            continue

        confirmacao = input(
            f"Tem certeza que deseja remover o registro [{id_alvo}]? [S/N] "
        ).strip().upper()

        if confirmacao in ("S", "SIM"):
            remover_item(registros_cartao, id_alvo)
        else:
            console.print("Remoção cancelada.")

    elif usuario == 5:
        time.sleep(0.6)
        cabecalho("Fechando programa...")
        break

    else:
        time.sleep(1.5)
        console.print("Opção inválida")
        continue

