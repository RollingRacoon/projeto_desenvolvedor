metros = float(input("Insira a medida desejada para conversão usando apenas números: "))
print("\n|------ Conversões ------|\n| 1 - Centímetros    (cm)|\n| 2 - Quilômetros    (km)|\n| 3 - Milímetros     (mm)|\n| 4 - Polegadas      (in)|\n| 5 - Pés            (ft)|\n| 6 - Milhas         (mi)|")
conversao = int(input("\nDigite qual oçpão de conversão deseja: "))
match conversao:
    case 1:
        centimetros = metros * 100
        print(f"\nO valor pós-conversão [metros -> centímetros] é: {centimetros}cm")
    case 2:
        quilometros = metros / 1000
        print(f"\nO valor pós-conversão [metros -> quilômetros] é: {quilometros}km")
    case 3:
        milimetros = metros * 1000
        print(f"\nO valor pós-conversão [metros -> milímetros] é: {milimetros}mm")
    case 4:
        polegadas = metros * 39.37
        print(f"\nO valor pós-conversão [metros -> polegadas] é: {polegadas}in")
    case 5:
        pes = metros * 3.281
        print(f"\nO valor pós-conversão [metros -> pés] é: {pes}ft")
    case 6:
        milhas = metros / 1609
        print(f"\nO valor pós-conversão [metros -> milhas] é: {milhas}mi")
    case _:
        print("Opção inválida ou não mapeada!")