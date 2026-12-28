# Meu Assistente
 
Programa de terminal, feito em Python, para registrar gastos no cartão. Os dados ficam salvos em um arquivo JSON no próprio computador.
 
Esta é a primeira versão do projeto, criada para praticar o que venho estudando em Python.
 
## O que o programa faz
 
- **Adicionar:** registra o nome do cartão, a descrição da compra e o valor. A data e a hora são preenchidas automaticamente.
- **Listar:** mostra todos os registros, com ID, data, cartão, descrição e valor.
- **Editar:** altera um registro pelo ID. Campos deixados em branco mantêm o valor atual.
- **Remover:** apaga um registro pelo ID, depois de uma confirmação.
 
## Formatos de valor aceitos
 
| Digitado | Valor salvo |
|---|---|
| `1500` | R$ 1.500,00 |
| `1.500` | R$ 1.500,00 |
| `1.500,75` | R$ 1.500,75 |
| `1,50` ou `1.50` | R$ 1,50 |
 
Zero, valores negativos, textos e formatos ambíguos (como `1,500`) são recusados.
 
## Como executar
 
É necessário ter o Python 3.9 ou superior.
 
1. Baixe ou clone este repositório.
2. Abra o terminal na pasta do projeto.
3. Instale a dependência:
 
```
pip install -r requirements.txt
```
 
4. Execute o programa:
 
```
python main.py
```
 
O arquivo `registros_cartao.json` é criado automaticamente na primeira execução.
 
## Organização dos arquivos
 
```
├── main.py              # Menu e fluxo principal
├── funcoes/
│   ├── arquivo.py       # Leitura, edição, remoção e conversão de valores
│   ├── menu.py          # Cabeçalho e opções do menu
│   └── registrar.py     # Inclusão de novos gastos
└── requirements.txt     # Dependências
```
 
## Tecnologias
 
- Python
- JSON, para salvar os dados
- Biblioteca [rich](https://github.com/Textualize/rich), para exibir mensagens no terminal
 
## Conceitos praticados
 
Funções, módulos, listas e dicionários, manipulação de arquivos, tratamento de erros e expressões regulares.
 