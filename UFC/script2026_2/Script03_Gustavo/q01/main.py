# Questão 1 — Cadastro e classificação de alunos
# Desenvolva um programa que leia um arquivo alunos.json contendo uma lista de alunos com nome e duas notas.
# [
#  {"nome": "Ana", "nota1": 8.0, "nota2": 7.5},
#  {"nome": "Carlos", "nota1": 5.0, "nota2": 6.0},
#  {"nome": "Mariana", "nota1": 9.0, "nota2": 8.5}
# ]
# 1. Calcular a média de cada aluno.
# 2. Classificar como aprovado (média maior ou igual a 7) ou reprovado.
# 3. Exibir o nome, a média e a situação de cada aluno.
# 4. Identificar o aluno com a maior média.
# 5. Salvar os resultados em um arquivo resultado.json.

import json

with open('alunos.json', 'r', encoding='utf-8') as archive:
    data = json.load(archive)

students_average_grades = []

for student in data:
    media = (student["nota1"] + student["nota2"]) / 2
    
    situation = "Aprovado" if media >= 7 else "Reprovado"
    
    print(f"Nome: {student['nome']} | Média: {media:.2f} | Situação: {situation}")
    
    students_average_grades.append({
        "name": student["nome"], 
        "average_grade": media,
        "status": situation
    })

print("-" * 40)

top_student = max(students_average_grades, key=lambda x: x["average_grade"])

print(f"Aluno com a maior média: {top_student['name']} ({top_student['average_grade']:.2f})")

with open('dados_alunos_final.json', 'w', encoding='utf-8') as archive:
    json.dump(students_average_grades, archive, indent=4, ensure_ascii=False)
