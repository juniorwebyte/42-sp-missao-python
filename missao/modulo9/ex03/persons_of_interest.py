#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# persons_of_interest.py

def famous_births(pessoas): # Recebe um dicionário com informações de pessoas e exibe frases formatadas ordenadas por data de nascimento.
    # Ordena as pessoas pela data de nascimento (convertida para inteiro)
    ordenadas = sorted( 
        pessoas.values(), # Obtém a lista de dicionários das pessoas
        key=lambda pessoa: int(pessoa["date_of_birth"]) # Função que extrai a data de nascimento para ordenação
    )

    # Exibe as frases no formato pedido
    for pessoa in ordenadas: # Itera sobre a lista ordenada
        print(f"{pessoa['name']} is a great scientist born in {pessoa['date_of_birth']}.") # Imprime a frase formatada


# Exemplo fornecido
women_scientists = {
    "ada":     { "name": "Ada Lovelace",   "date_of_birth": "1815" }, # primeira programadora de computadores do mundo
    "cecilia": { "name": "Cecila Payne",   "date_of_birth": "1900" }, # descobriu a composição química das estrelas 
    "lise":    { "name": "Lise Meitner",   "date_of_birth": "1878" }, # co-descobridora da fissão nuclear 
    "grace":   { "name": "Grace Hopper",   "date_of_birth": "1906" },  # desenvolveu a primeira linguagem de programação 
}

famous_births(women_scientists) # Saída esperada: