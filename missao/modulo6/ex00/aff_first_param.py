#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# aff_first_param.py

import sys # Importa o módulo sys para acessar os argumentos da linha de comando

def main(): # Define a função principal
	# Se um primeiro parâmetro for fornecido, imprima-o; caso contrário, imprima "nenhum"
	if len(sys.argv) > 1: # Verifica se há mais de um argumento (o primeiro é o nome do script)
		print(sys.argv[1]) # Imprime o primeiro argumento fornecido
	else: # Se não houver argumentos adicionais
		print("none$") # Imprime "none"

if __name__ == "__main__": # Verifica se o script está sendo executado diretamente
	main() # Chama a função principal

