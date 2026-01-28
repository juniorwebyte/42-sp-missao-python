#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# family_affairs.py

def find_the_redheads(familia): # Recebe um dicionário com nomes e cores de cabelo e retorna uma lista de nomes com cabelo ruivo.
    # Filtra as chaves (nomes) cujo valor (cor do cabelo) seja "red"
    ruivos = filter(lambda nome: familia[nome] == "red", familia.keys()) # Aplica o filtro
    return list(ruivos) # Converte o filtro em uma lista e retorna.


# Exemplo fornecido
familia_dupont = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}

print(find_the_redheads(familia_dupont)) # Saída esperada: ['florian', 'david', 'franck']