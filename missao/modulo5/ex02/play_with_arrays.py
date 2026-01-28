#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# play_with_arrays.py

original_array = [2, 8, 9, 48, 8, 22, -12, 2] # Define o array original com os valores fornecidos.
new_array = [x + 2 for x in original_array if x > 5] # Cria um novo array adicionando 2 a cada elemento do array original que seja maior que 5.

print(original_array) # Exibe o array original.
print(new_array) # Exibe o novo array.