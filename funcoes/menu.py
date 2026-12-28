def cabecalho(txt):
    print('-=' * 20)
    print(f'{txt}'.center(40))
    print('-=' * 20)

def menu():
    cabecalho("MENU PRINCIPAL")
    print(f"""
    1 - Adicionar registro
    2 - Listar registros
    3 - Editar registro
    4 - Remover registro
    5 - Fechar programa""")