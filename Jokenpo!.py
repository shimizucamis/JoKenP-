#Bibliotecas importadas
import random

#Funções
def validador(pergunta, min, max):
    x = int(input(pergunta))
    while ((x < min) or (x > max)):
        x = int(input(pergunta))
    return x

def vencedor(jogador_1, jogador_2):
    global vitorias_jogador1, vitorias_jogador2, empate
    match (jogador_1):
        case 1:
            if jogador_2 == 2:
                vitorias_jogador2 += 1
            elif jogador_2 == 3:
                vitorias_jogador1 += 1
            else:
                empate += 1
        case 2:
            if jogador_2 == 1:
                vitorias_jogador1 += 1
            elif jogador_2 == 3:
                vitorias_jogador2 += 1
            else:
                empate += 1
        case 3:
            if jogador_2 == 1:
                vitorias_jogador2 += 1
            elif jogador_2 == 2:
                vitorias_jogador1 += 1
            else:
                empate += 1
    resultados = [vitorias_jogador1, vitorias_jogador2, empate]
    return resultados 




#Variáveis
cabecalho = '''
Vamo jogar jokenpô!
É você contra o computador.
'''
opcoes_jogadas = '''
1 - Pedra
2 - Papel
3 - Tesoura
'''
rodape = 'Para finalizar o jogo e verificar o placar, informe o número zero.'

mensagem_vitoria = 'Vitória!'

mensagem_derrota = 'A tecnologia venceu!'

mensagem_empate = 'Empate justo!'

placar = '\n-------PLACAR FINAL-------'

jogadas = []
resultado = []
vitorias_jogador1 = 0
vitorias_jogador2 = 0
empate = 0

#Programa
print(cabecalho)
print(opcoes_jogadas)
print(rodape)

while True:
    jogador_1 = validador('Informe a sua jogada e boa sorte!\n', 0, 3)
    if not jogador_1:
        break
    jogador_2 = random.randint(1,3)
    print(f'Seu oponente jogou: {jogador_2}\n')
    print(opcoes_jogadas)
    jogadas.append([jogador_1, jogador_2])
    resultado = vencedor(jogador_1, jogador_2)

print('\nJogadas realizadas')
for jogada in jogadas:
    for dado in jogada:
        print({dado}, end = ' ')
    print( )
        
print(placar)
if (resultado[0] > resultado[1] and resultado[0] > resultado[2]):
    print(mensagem_vitoria.center(len(placar)))
elif (resultado[0] < resultado[1] and resultado[2] < resultado[1]):
    print(mensagem_derrota.center(len(placar)))
else:
    print(mensagem_empate.center(len(placar)))
print('--------------------------\n')
print(f'Suas vitórias: {resultado[0]}')
print(f'Vitórias do seu oponente: {resultado[1]}')
print(f'Quantidade de empates: {resultado[2]}')

