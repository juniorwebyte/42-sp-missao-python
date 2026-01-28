#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# password.py

password = "42sp" # Aqui eu defini uma senha padrao para o sistema.
print("Insira a senha:") # Solicita ao usuario que insira a senha.
user_input = input() # Solicita ao usuario que insira a senha.

if user_input == password: # Compara a senha inserida com a senha padrao.
    print("CERTIFICAÇAO OK") # Se as senhas coincidirem, exibe a mensagem de acesso concedido.
else: # Se as senhas nao coincidirem, exibe a mensagem de acesso negado.
    print("ACESSO NEGADO") # Mensagem exibida quando o acesso e negado.