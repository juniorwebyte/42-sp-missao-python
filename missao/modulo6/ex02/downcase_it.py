#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# downcase_it.py

import sys # Importa o módulo sys para acessar os argumentos da linha de comando

def main(): # Define a função principal
	# Se houver exatamente 1 parâmetro (além do nome do programa), imprime em minúsculas
	if len(sys.argv) == 2: # Verifica se há exatamente 2 argumentos (o primeiro é o nome do script)
		print(sys.argv[1].lower()) # Imprime o primeiro argumento em minúsculas
	else: # Se não houver exatamente 1 parâmetro
		print("none") # Imprime "none"

if __name__ == "__main__": # Verifica se o script está sendo executado diretamente
	main() # Chama a função principal
