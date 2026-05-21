def calculadora():
    print("--- Calculadora Simples ---")
    print("1. Soma (+) ")
    print("2. Subtração (-)")
    print("3. Multiplicação (*)")
    print("4. Divisão (/)")

    escolha = input("\nEscolha a operação (1/2/3/4): ")

    try:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
    except ValueError:
        print("Entrada inválida. Digite apenas números.")
        return

    if escolha == '1':
        print(f"Resultado: {num1} + {num2} = {num1 + num2}")
    elif escolha == '2':
        print(f"Resultado: {num1} - {num2} = {num1 - num2}")
    elif escolha == '3':
        print(f"Resultado: {num1} * {num2} = {num1 * num2}")
    elif escolha == '4'
        if num2 == 0:
            print("Erro! Divisão por zero.")
        else:
            print(f"Resultado: {num1} / {num2} = {num1 / num2}")
    else:
        print("Opção inválida!")

calculadora()