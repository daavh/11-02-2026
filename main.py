class Aluno:
    def __init__(self, nome, turma, serie):
        self.nome = nome
        self.turma = turma
        self.serie = serie
    def apresentar(self):
        print(f"Nome: {self.nome}")    
        print(f"Turma: {self.turma}")    
        print(f"Serie: {self.serie}") 
        print("-" * 10)

alunos = []

while True:
    print("\n=== SISTEMA DE CADASTRO DE ALUNOS ===")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Sair")

    opcao = input("Escolher uma opção")

    if opcao == "1":
        nome = input("Digite o nome do aluno: ")
        turma = input("Digite a turma: ")
        serie = input("Digite a serie: ")

        aluno = Aluno(nome, turma, serie)
        alunos.append(aluno)
        print("Aluno cadastrado com sucesso!")

    elif opcao == "2":
        print("\n=== ALUNOS CADASTRADOS ===")
        for aluno in alunos:
            aluno.apresentar()
    elif opcao == "3":
        print("Opção inválida. Tente novamente.")