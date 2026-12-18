
calcular = "s"

while calcular == "s":

    print("=== CALCULADORA ===")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    opcao = input("Qual cálculo você precisa?: ")
    num1 = float(input ("Digite o primeiro número: "))
    num2 = float(input ("Digite o segundo número: "))

    if opcao == "1":
        print("Resultado:", num1 + num2)

    elif opcao == "2":
         print("Resultado:", num1 - num2)

    elif opcao == "3":
         print("Resultado:", num1 * num2)

    elif opcao == "4":
        if num2 == 0:
            print("Não é possível dividir por zero.")
        else:
            print("Resultado:", num1 / num2)

    else:
        print("Operação inválida.")

    calcular = input("Deseja fazer outra operação? (s/n): ")

print("Calculadora encerrada.")

 