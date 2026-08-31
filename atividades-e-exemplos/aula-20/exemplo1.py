numeros: list[list[int]] = [
    [10,20,30],
    [40,50,60],
    [70,80,90]
    ]
print("\nAntes da substituição:\n")
print("|",numeros[0][0],"|",numeros[0][1],"|",numeros[0][2],"|")
print("|",numeros[1][0],"|",numeros[1][1],"|",numeros[1][2],"|")
print("|",numeros[2][0],"|",numeros[2][1],"|",numeros[2][2],"|")
numeros[1][1] = 100
print("\nDepois da substituição:\n")
print("|",numeros[0][0],"|",numeros[0][1]," |",numeros[0][2],"|")
print("|",numeros[1][0],"|",numeros[1][1],"|",numeros[1][2],"|")
print("|",numeros[2][0],"|",numeros[2][1]," |",numeros[2][2],"|")
print("\nTotal de linhas:", len(numeros))
print("Total de colunas:", len(numeros[0]))
for col in range(len(numeros[0])):
    print(numeros[0][col])