#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# i_got_that.py

while True: # Inicia um loop infinito. Deixando o programa rodando até que seja interrompido.
    user_input = input("O que você tem a dizer? : ") # Solicita ao usuário que insira uma frase ou palavra.
    if user_input == "STOP": # Se o usuário digitar "STOP", o loop será interrompido.
        break # Sai do loop.
    print("Entendi! Mais alguma coisa? : ", end="") # Responde ao usuário pedindo mais informações.