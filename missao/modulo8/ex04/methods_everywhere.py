#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# methods_everywhere.py

import sys # Importa o módulo sys para acessar argumentos da linha de comando

# Método shrink: exibe os primeiros 8 caracteres
def shrink(text): # Define o método shrink
    print(text[:8]) # Imprime os primeiros 8 caracteres 

# Método enlarge: adiciona 'Z' até a string ter 8 caracteres, depois exibe
def enlarge(text): # Define o método enlarge
    while len(text) < 8: # Enquanto o comprimento for menor que 8
        text += 'Z' # Adiciona 'Z' ao final da string
    print(text) # Imprime a string modificada

args = sys.argv[1:] # Obtém os argumentos da linha de comando, excluindo o nome do script 

# Se não houver parâmetros
if not args:
    print("none") # Imprime "none"
else: # Se houver parâmetros
    for arg in args: # Itera sobre cada argumento
        length = len(arg) # Obtém o comprimento da string
        if length > 8: # Se a string tiver mais de 8 caracteres
            shrink(arg) # Chama o método shrink
        elif length < 8: # Se a string tiver menos de 8 caracteres
            enlarge(arg) # Chama o método enlarge
        else:  # exatamente 8 caracteres
            print(arg) # Imprime a string como está
