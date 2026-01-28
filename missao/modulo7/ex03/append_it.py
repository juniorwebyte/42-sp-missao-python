#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# append_it.py

import sys # Importa o módulo sys para acessar os argumentos da linha de comando

def main(): # Define a função principal
    args = sys.argv[1:] # Obtém os argumentos fornecidos, excluindo o nome do script

    if not args: # Se não houver argumentos fornecidos
        print("none") # Imprime "none"
        return # Sai da função principal

    for word in args: # Itera sobre cada argumento fornecido
        # Verifica se termina com "ism" usando .find()
        # Se terminar com "ism", ignore
        if word.find("ism", max(0, len(word)-3)) != -1:   
            continue # Ignora palavras que já terminam com "ism"   
        
        # Caso contrário, imprime anexando "ism"
        print(word + "ism") # Imprime a palavra com "ism" anexado 

if __name__ == "__main__": # Verifica se o script está sendo executado diretamente
    main() # Chama a função principal
