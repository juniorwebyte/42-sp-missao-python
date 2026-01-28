#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# mult.py

password = "42sp" # Aqui eu defini uma senha padrao para o sistema.
#user_input = input() # Solicita ao usuario que insira a senha.

print("Insira o primeiro numero:") # Solicita ao usuário que insira o primeiro número inteiro.
a = int(input()) # Lê o primeiro número inteiro inserido pelo usuário.
print("Insira o segundo numero:") # Solicita ao usuário que insira o segundo número inteiro.
b = int(input()) # Lê o segundo número inteiro inserido pelo usuário.

product = a * b # Calcula o produto dos dois números.
print(f"{a} x {b} = {product}") # Exibe o produto no formato "a x b = produto".

if product > 0: # Verifica se o produto é positivo.
    print("O resultado e positivo.") # Se for positivo, exibe a mensagem correspondente.
elif product < 0: # Verifica se o produto é negativo.
    print("O resultado e negativo.") # Se for negativo, exibe a mensagem correspondente.
else: # Caso o produto seja zero.
    print("O resultado é positivo e negativo..") # Se for zero, exibe a mensagem correspondente.