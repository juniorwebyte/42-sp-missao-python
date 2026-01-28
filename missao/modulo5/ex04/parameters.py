#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# parameters.py

import sys # Importa o módulo sys para acessar os argumentos da linha de comando.

num_params = len(sys.argv) - 1 # Calcula o número de parâmetros fornecidos (exclui o nome do script).
print(f"Número de parâmetros: {num_params}.") # Exibe o número de parâmetros.