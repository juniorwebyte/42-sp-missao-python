#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# string_are_arrays.py

import sys # Importa o módulo sys para acessar os argumentos da linha de comando

def main(): # Define a função principal
    # Deve haver exatamente 1 parâmetro além do nome do script
    if len(sys.argv) != 2: # Verifica se há exatamente 2 argumentos (o primeiro é o nome do script)
        print("none") # Imprime "none"
        return # Sai da função principal

    s = sys.argv[1] # Obtém o parâmetro fornecido
    # Conta apenas 'z' minúsculo
    zs = [c for c in s if c == 'z'] # Cria uma lista com todos os caracteres 'z' encontrados na string

    '''a função do c é ser a variável temporária que representa cada caractere (ou cada elemento) da sequência s enquanto a list comprehension percorre essa sequência.

    for c in s → para cada elemento de s, ele é chamado de c.

    if c == 'z' → seleciona apenas os elementos cujo valor é 'z'.

    [c for ...] → coloca esses elementos (os c que passaram no filtro) dentro da lista zs.'''

    if zs: # Se houver pelo menos um 'z'
        print("".join(zs)) # Imprime todos os 'z' encontrados concatenados
    else: # Se não houver nenhum 'z'
        print("none") # Imprime "none"

if __name__ == "__main__": # Verifica se o script está sendo executado diretamente
    main() # Chama a função principal
