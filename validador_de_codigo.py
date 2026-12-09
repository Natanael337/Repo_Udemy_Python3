'''
Exercicio 2 - "Validador de Código"
- Exercicio de IA(Gemini) | 09/12/2026
'''

senha = 2177
acesso = False
c = 1
tentativas = 0

for c in range (0, 3):
    teste = int(input(f'\nEssa é a Sua {c+1}° Tentativa \nInforme a Senha: '))
    if teste != senha:
        print('Senha Incorreta: Acesso Negado!')
        tentativas += 1
        if tentativas == 3:
            print('Limite de Tentativas Atingido: Conta Bloqueada!')
            break
    else: 
        print('Senha Correta: Acesso Liberado!')
        acesso = True
        break
