#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# help_your_professor.py

def average(turma): # Recebe um dicionário com nomes de alunos e suas pontuações, retorna a média das pontuações.
    # Soma todas as pontuações e divide pelo total de alunos
    return sum(turma.values()) / len(turma) # Calcula e retorna a média


# Exemplos fornecidos
class_3B = {
    "marine": 18,
    "jean": 15,
    "coline": 8,
    "luc": 9
}

class_3C = {
    "quentin": 17,
    "julie": 15,
    "marc": 8,
    "stephanie": 13
}
# Saída esperada: Average for class 3B: 12.5. 
print(f"Average for class 3B: {average(class_3B)}.") # Média calculada como (18 + 15 + 8 + 9) / 4 = 12.5
# Saída esperada: Average for class 3C: 13.25. 
print(f"Average for class 3C: {average(class_3C)}.") # Média calculada como (17 + 15 + 8 + 13) / 4 = 13.25

