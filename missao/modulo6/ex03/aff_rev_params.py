#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# aff_rev_params.py

import sys # Importa o módulo sys para acessar os argumentos da linha de comando 

def main(): # Define a função principal
	# Se houver menos de 2 parâmetros (além do nome do programa), imprime "none"
	if len(sys.argv) - 1 < 2: # Verifica se há menos de 2 argumentos (o primeiro é o nome do script)
		print("none") # Imprime "none"
		return # Sai da função principal
    # Imprime os parâmetros em ordem reversa, um por linha
	for arg in reversed(sys.argv[1:]): # Itera sobre os argumentos fornecidos, exceto o nome do script, em ordem reversa
		print(arg) # Imprime cada argumento

if __name__ == "__main__": # Verifica se o script está sendo executado diretamente
	main() # Chama a função principal