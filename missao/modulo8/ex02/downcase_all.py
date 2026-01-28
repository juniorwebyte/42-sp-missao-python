#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# downcase_all.py

import sys # Importa o módulo sys para acessar argumentos da linha de comando

# Sua definição de método
def downcase_it(text): # Define o método downcase_it
    return text.lower() # Retorna o texto em minúsculas

# Programa principal
args = sys.argv[1:] # Obtém os argumentos da linha de comando, excluindo o nome do script

if not args: # Verifica se não há argumentos fornecidos
    print("none") # Imprime "none" se nenhum argumento for fornecido
else: # Se houver argumentos
    for arg in args: # Itera sobre cada argumento
        print(downcase_it(arg)) # Imprime o argumento convertido para minúsculas usando o método downcase_it