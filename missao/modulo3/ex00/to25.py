#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# to25.py

print("Digite um número menor que 25") # Solicita ao usuário que insira um número inteiro menor que 25.
number = int(input()) # Lê o número inteiro inserido pelo usuário.

if number > 25: # Verifica se o número é maior que 25.
    print("Erro, o numero e maior que 25") # Se for maior que 25, exibe a mensagem de erro.
else: # Se o número for menor ou igual a 25, inicia o loop.
    while number <= 25: # Enquanto o número for menor ou igual a 25, executa o loop.
        print(f"Dentro do loop, minha variável é {number}") # Exibe o valor atual da variável number.
        number += 1 # Incrementa o valor de number em 1 a cada iteração do loop.