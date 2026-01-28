#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# scope_that.py

# Método que recebe um parâmetro e adiciona 1 a ele
def add_one(x): # Define o método add_one que recebe um parâmetro x
    x = x + 1 # Adiciona 1 ao valor de x
    return x # Retorna o novo valor de x

# Corpo do programa
variable = 10  # Define uma variável

print(variable)       # Exibe a variável original
variable = add_one(variable)   # Chama o método
print(variable)       # Exibe novamente a variável após a chamada do método
