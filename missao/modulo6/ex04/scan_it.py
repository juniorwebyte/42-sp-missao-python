#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# scan_it.py

import sys # Importa o módulo sys para acessar os argumentos da linha de comando
import re  # Importa o módulo re para operações com expressões regulares

def main(): # Define a função principal
	# Deve receber exatamente 2 parâmetros: palavra-chave e string a pesquisar
	if len(sys.argv) != 3: # Verifica se há exatamente 3 argumentos (o primeiro é o nome do script)
		print("none") # Imprime "none"
		return # Sai da função principal
    # Extrai os parâmetros
	key = sys.argv[1] # Primeiro parâmetro: palavra-chave
	text = sys.argv[2] # Segundo parâmetro: string a pesquisar
	# usar re.findall com lookahead para contar ocorrências (inclui sobreposições)
	pattern = re.escape(key) # Escapa caracteres especiais na palavra-chave
	matches = re.findall(r'(?={})'.format(pattern), text) # Encontra todas as ocorrências da palavra-chave na string
    # Conta e imprime o número de ocorrências ou "none" se for zero
	count = len(matches) # Conta o número de correspondências encontradas
	if count == 0: # Se nenhuma correspondência for encontrada
		print("none") # Imprime "none"
	else: # Se houver correspondências
		print(count) # Imprime o número de ocorrências encontradas

if __name__ == "__main__": # Verifica se o script está sendo executado diretamente
	main() # Chama a função principal
