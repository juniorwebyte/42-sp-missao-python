#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# multiplication_table.py

print("Isira um número inteiro para ver sua tabuada:") # Solicita ao usuário que insira um número inteiro para ver sua tabuada.
number = int(input()) # Lê o número inteiro inserido pelo usuário.

for i in range(10): # Inicia um loop que vai de 0 a 9.
    print(f"{i} x {number} = {i * number}") # Exibe a tabuada do número no formato "i x number = resultado".  