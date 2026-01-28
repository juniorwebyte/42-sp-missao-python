#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# play_with_arrays.py

original_array = [2, 8, 9, 48, 8, 22, -12, 2] # Define o array original com os valores fornecidos.
new_set = {x + 2 for x in original_array if x > 5} # Cria um novo conjunto adicionando 2 a cada elemento do array original que seja maior que 5.

print(original_array) # Exibe o array original.
print(new_set) # Exibe o novo conjunto.