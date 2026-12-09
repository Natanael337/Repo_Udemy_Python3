'''
Exercicio 1 - "Caixa Registradora"
- Exercicio de IA(Gemini) | 09/12/2026
'''
total = 0
qtd_total = 0

while True:
    nome = input('\nDigite o Nome do Produto: ')
    preco = float(input('Digite o Preço do Produto: R$'))
    if preco <=0:
        print('Preço Inválido! Digite um Valor Maior que 0.')
        break
    qtd = int(input('Digite a Quantidade de Produtos: '))
    preco = preco * qtd
    total += preco
    qtd_total += qtd

    validador = input('Deseja Continuar? [s/n]')
    validador = validador.lower()
    if validador == 'n':
        break

print(f'\nQuantidade Total de Produtos: {qtd_total}')
print(f'Valor Total da Compra: R${total:.2f}')
