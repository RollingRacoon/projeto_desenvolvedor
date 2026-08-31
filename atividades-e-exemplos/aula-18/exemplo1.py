# Um vetor, também chamado de array ou lista, é criado com colchetes. Eles começam por 0, então: 0, 1, 2, 3, 4...
alunos = ["Ana", "Bruno", "Carlos", "Daniela", "Eduardo"] # Podem armazenar Strings
print(alunos[2]) # Esse da print na terceira posição do Vetor, nesse caso: Carlos
nota = [8, 7.5, 9, 6, 5.7] # Podem armazenar números
presencas = [True, True, False, True, False] # E podem armazenar Booleans

# Não muito utilizado e mais "formal", mas pode-se especificar o que cada lista armazena.
# Se for uma lista que armazena só números inteiros:
ex1: list[int] = [1, 2, 3, 4]
# Mesma coisa para Strings, Floats e Booleans:
ex2: list[str] = ["A", "B", "C"]
ex3: list[float] = [1.5, 5.2, 7.9]
ex4: list[bool] = [True, False]
# A tipagem ajuda a evitar que valores incompatíveis sejam adicionados ao vetor