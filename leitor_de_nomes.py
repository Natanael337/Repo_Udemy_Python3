'''
Exercicio 3 - "Leitor de Nomes"
- Exercicio de IA(Gemini) | 10/12/2026
'''

qtd = 0

nome = input('Digite o Seu Nome: ')
lista = nome.split()
qtdp = len(lista[0])
nome = nome.lower()
print(f'Nome Interamente em Minúsuclas: {nome}')
nome = nome.upper()
print(f'Nome Inteiramente em Maiúsculas: {nome}')
nome = nome.strip()
nome = nome.replace(' ', '')
qtd = len(nome)
print(f'Quantidade de Letras em Seu Nome: {qtd}')
print(f'Primeiro Nome: {lista[0]}')
print(f'Quantidade de Letras do Primeiro Nome: {qtdp}')
