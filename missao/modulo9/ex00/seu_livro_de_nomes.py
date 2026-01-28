#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# seu_livro_de_nomes.py

def array_de_nomes(pessoas): # Recebe um dicionário com nomes e sobrenomes e retorna uma lista de nomes completos formatados.
    nomes = [] # Lista vazia para armazenar os nomes completos.
    for primeiro, sobrenome in pessoas.items(): # Itera sobre os pares chave-valor do dicionário.
        nome_completo = primeiro.capitalize() + " " + sobrenome.capitalize() # Formata o nome completo com a primeira letra maiúscula.
        nomes.append(nome_completo) # Adiciona o nome completo formatado à lista.
    return nomes # Retorna a lista de nomes completos.


# Exemplo dado na questão
pessoas = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
}

print(array_de_nomes(pessoas)) # Saída esperada: ['Jean Valjean', 'Grace Hopper', 'Xavier Niel', 'Fifi Brindacier']