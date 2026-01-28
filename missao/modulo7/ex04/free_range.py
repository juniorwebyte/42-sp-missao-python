#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# free_range.py

import sys # Importa o módulo sys para acessar os argumentos da linha de comando

def main(): # Define a função principal
    # Verifica número de parâmetros
    if len(sys.argv) != 3: # Deve haver exatamente 2 argumentos (além do nome do script)
        print("none") # Imprime "none"
        return # Sai da função principal

    try: # Tenta converter os argumentos para inteiros
        start = int(sys.argv[1]) 
        end = int(sys.argv[2]) 
    except ValueError: # Se a conversão falhar
        print("none") # Imprime "none"
        return # Sai da função principal

    # start deve ser estritamente menor que end
    if start > end: 
        print("none") # Imprime "none"
        return # Sai da função principal

    # Construção do array usando range
    arr = list(range(start, end + 1)) # Cria uma lista do intervalo de start a end (inclusive)

    print(arr) # Imprime o array resultante

if __name__ == "__main__": # Verifica se o script está sendo executado diretamente
    main() # Chama a função principal
