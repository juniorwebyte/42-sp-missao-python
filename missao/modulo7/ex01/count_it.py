#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# count_it.py

import sys # Importa o módulo sys para acessar os argumentos da linha de comando

def main(): # Define a função principal
	args = sys.argv[1:] # Obtém os argumentos fornecidos, excluindo o nome do script
	if not args: # Se não houver argumentos fornecidos
		print("none") # Imprime "none"
		return # Sai da função principal
	print(f"parameters: {len(args)}") # Imprime o número de parâmetros fornecidos
	for p in args: # Itera sobre cada parâmetro fornecido
		print(f"{p}: {len(p)}") # Imprime o parâmetro e seu comprimento

if __name__ == "__main__": # Verifica se o script está sendo execut
	main() # Chama a função principalado diretamente
