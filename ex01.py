#pergunta qual rotina deseja executar
import pandas as pd 

op = int(input("Qual rotina deseja executar?\n 1-Par ou ímpar\n 2-Comparação entre dois números \n 3-Dobro\n"))

match op:
    case 1: #dizer se o número escolhido é par ou ímpar
        num = int(input("Escolha um número: "))
        if num % 2 == 0:
            print(f"O número {num} é par")
        else:
            print(f"O número {num} é ímpar")

    case 2: #comparar dois números e dizer quem é maior
        n1 = int(input("Número 1: "))
        n2 = int(input("Número 2: "))
        if n1 > n2:
            print(f"O número {n1} é maior que {n2}")
        elif n1 < n2:
            print(f"O número {n1} é menor que {n2}")
        else:
            print(f"O número {n1} é igual a {n2}")

    case 3: #calcular o dobro de um número
        num = int(input("Escolha um número: "))
        print(f"O dobro de {num} é {num*2}")

    case _:
        print("Opção Inválida")
