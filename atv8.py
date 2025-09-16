aluno = input("o aluno esta matriculado?(S/N):\n")
multa = input("tem alguma multa a pagar?:(S/N)\n") 
livros = input("tem quantos livros emprestados?:\n") 
if aluno == "S" or multa =="S" and livros <3:
    print("pode alugar um livro")
else:
    print("nao pode alugar")