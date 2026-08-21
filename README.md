# Par ou Ímpar

Jogo de par ou ímpar em Python, jogado pelo terminal contra o computador.

## Como funciona

- Você digita um número.
- O computador sorteia um número entre 0 e 10.
- Os dois valores são somados.
- Você escolhe se aposta em **Par (P)** ou **Ímpar (I)** para o total.
- Se acertar, ganha um ponto e o jogo continua. Se errar, o jogo acaba e mostra quantas vezes você venceu.

## Como jogar

Pré-requisito: ter o [Python](https://www.python.org/) instalado.

```bash
python par_ou_impar.py
```

Durante o jogo, você verá as seguintes perguntas:

```
diga um valor: 4
 voçê quer Par ou Impar? [P/I]: P
voçê jogou 4 e o computador 7. Total de 11
deu impar
voce perdeu!
 GAME OVER, voçê venceu 0 vezes
```

## Regras

- Digite um número inteiro quando for solicitado.
- Responda `P` para Par ou `I` para Ímpar (maiúscula ou minúscula, o jogo ajusta sozinho).
- O jogo continua rodada após rodada até você errar a aposta.
- O placar final mostra o total de vitórias antes da derrota.

## Tecnologias

- Python 3 (biblioteca padrão: `random` e `time`)

## Licença

Este projeto está sob a licença MIT.
