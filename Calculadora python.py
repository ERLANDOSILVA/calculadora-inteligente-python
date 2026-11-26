
opcao = ""

while opcao != "0":
    print("==============================")
    print("    CALCULADORA INTELIGENTE")
    print("==============================")
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        # Soma
        try:
            numero1 = float(input("Digite o primeiro número: "))
            numero2 = float(input("Digite o segundo número: "))

            resultado = numero1 + numero2
            print("O resultado da adição é:", resultado)

        except ValueError:
            print("Entrada inválida! Digite apenas números.")

    elif opcao == "2":
        # Subtração
        try:
            numero1 = float(input("Digite o primeiro número: "))
            numero2 = float(input("Digite o segundo número: "))

            resultado = numero1 - numero2
            print("O resultado da subtração é:", resultado)

        except ValueError:
            print("Entrada inválida! Digite apenas números.")

    elif opcao == "3":
        # Multiplicação
        try:
            numero1 = float(input("Digite o primeiro número: "))
            numero2 = float(input("Digite o segundo número: "))

            resultado = numero1 * numero2
            print("O resultado da multiplicação é:", resultado)

        except ValueError:
            print("Entrada inválida! Digite apenas números.")

    elif opcao == "4":
        # Divisão
        try:
            numero1 = float(input("Digite o primeiro número: "))
            numero2 = float(input("Digite o segundo número: "))

            if numero2 != 0:
                resultado = numero1 / numero2
                print("O resultado da divisão é:", resultado)
            else:
                print("Erro: não é possível dividir por zero.")

        except ValueError:
            print("Entrada inválida! Digite apenas números.")

    elif opcao == "0":
        print("Encerrando a Calculadora Inteligente. Até logo!")

    else:
        print("Opção inválida. Tente novamente.")

print("Fim do programa.")
