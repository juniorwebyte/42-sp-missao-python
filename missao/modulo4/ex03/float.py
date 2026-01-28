#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# float.py

number = float(input("Me dê um número: ")) # Solicita ao usuário que insira um número (pode ser decimal).

if number == int(number): # Verifica se o número é igual à sua versão inteira (ou seja, se não tem parte decimal).
    print("Este número é um inteiro.") # Se for igual, exibe que é um número inteiro.
else: # Caso contrário,
    print("Este número é um decimal.") # exibe que é um número decimal.  