#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# greetings_for_all.py

# sua definição de método aqui
def greetings(name="noble stranger"): # Define o método greetings com um parâmetro padrão
    if not isinstance(name, str): # Verifica se o nome não é uma string
        print("Error! It was not a name.") # Imprime uma mensagem de erro
    else: # Se o nome for uma string
        print(f"Hello, {name}.") # Imprime a saudação personalizada

# Testes
greetings('Alexandra') # Chama o método greetings com o nome "Alexandra"
greetings('Wil') # Chama o método greetings com o nome "Wil"
greetings() # Chama o método greetings sem argumentos, usando o valor padrão
greetings(42) # Chama o método greetings com um valor inválido (não string)