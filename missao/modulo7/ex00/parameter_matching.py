#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# parameter_matching.py

import sys # Importa o módulo sys para acessar os argumentos da linha de comando

def main(): # Define a função principal
    if len(sys.argv) != 2: # Verifica se há exatamente 1 argumento (além do nome do script)
        print("none") # Imprime "none"
        return # Sai da função principal
    param = sys.argv[1] # Armazena o parâmetro fornecido
    try: # Solicita ao usuário que adivinhe o parâmetro
        answer = input("What was the parameter?") # Lê a resposta do usuário
    except EOFError: # Captura e trata a execução de EOFError
        # Se ocorrer um EOFError (por exemplo, se o usuário pressionar Ctrl+D), imprime uma mensagem e sai
        print("Nope, sorry...") # Imprime mensagem de erro
        return # Sai da função principal
    if answer == param: # Compara a resposta do usuário com o parâmetro fornecido
        print("Good job!") # Imprime mensagem de sucesso
    else: # Se a resposta estiver incorreta
        print("No, sorry...") # Imprime mensagem de erro

if __name__ == "__main__": # Verifica se o script está sendo executado diretamente
    main() # Chama a função principal
