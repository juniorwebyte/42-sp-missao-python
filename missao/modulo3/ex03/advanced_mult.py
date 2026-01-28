#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# advanced_mult.py

number = 0 # Inicializa a variável number com 0 para começar a gerar as tabelas de multiplicação.
while number <= 10: # Enquanto number for menor ou igual a 10, executa o loop para gerar as tabelas de multiplicação.
    result = "" # Inicializa uma string vazia para armazenar os resultados da tabela de multiplicação atual.
    multiplier = 0 # Inicializa a variável multiplier com 0 para começar a multiplicar.
    while multiplier <= 10: # Enquanto multiplier for menor ou igual a 10, executa o loop para calcular os produtos.
        result += str(number * multiplier) + " " # Adiciona o produto de number e multiplier à string result, seguido por um espaço.
        multiplier += 1 # Incrementa o valor de multiplier em 1 a cada iteração do loop.
    print(f"Table of {number}: {result.strip()}") # Exibe a tabela de multiplicação atual, removendo o espaço extra no final da string result.
    number += 1 # Incrementa o valor de number em 1 para passar para a próxima tabela de multiplicação.  