#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# isneg.py

number = int(input("Insira o primeiro numero: ")) # Solicita ao usuário que insira um número inteiro para que seja execultado a verificação.

if number < 0: # Verifica se o número inserido é negativo.
    print("Esse número é negativo.") # Se for negativo, exibe a mensagem correspondente.
elif number > 0: # Verifica se o número inserido é positivo.
    print("Esse número é positivo.") # Se for positivo, exibe a mensagem correspondente.
else: # Caso o número seja zero.
    print("Esse número pode ser positivo ou negativo.") # Se for zero, exibe a mensagem correspondente.   