from random import randint
import time
v = 0
while True:
    jogador = int(input('diga um valor: '))
    computador = randint(0, 10)
    total = jogador + computador
    tipo = str(input(' voçê quer Par ou Impar? [P/I]: ')).strip().upper()[0]
    while tipo not in 'PI' :
            tipo = str(input(' voçê quer Par ou Impar? [P/I]: ')).strip().upper()[0]
    print(f'voçê jogou {jogador} e o computador {computador}. Total de {total}')
    print('deu par' if total % 2 == 0 else 'deu impar')
    if tipo == 'P':
        if total % 2 == 0:
            print('voce venceu!')
            v += 1
        else:
            print('voce perdeu!')
            break
    elif tipo == 'I':
        if total % 2 == 1:
            print('voce venceu!')
        else:
            print('voce perdeu!')
            break
    print( ' vamos jogar novamente..')
print(f' GAME OVER, voçê venceu {v} vezes')

time.sleep(10)



