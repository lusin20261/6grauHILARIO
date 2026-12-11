print("*************----------------------*************")
print("------------///CALCULATOR EXTREME///------------")
print("*************----------------------*************")

while True:
    print(" ")
    print("¿Qué cálculo deseas efectuar?")
    print("1. multiplicar")
    print("2. radicación")
    print("3. división")
    print("4. suma")
    print("5. resta")
    print("6. potencia")
    print("7. salir")
    print("--------------------------------------------")

    opcion = input("Elige una opción: ")
    if opcion == "1":
        num1 = input("Ingresa el primer número")
        num1 = int(num1)
        num2 = input ("Ingresa el segundo número")
        num2 = int(num2)
        print("El resultado de la multiplicación es:", num1*num2)

    elif opcion == "2":
        num1 = input("Ingresa el primer número")
        num1 = int(num1)
        num2 = input ("Ingresa el segundo número")
        num2 = int(num2)
        print ("El resultado de la radicación es:", num1**(1/num2))

    elif opcion == "3":
        num1 = input("Ingresa el primer número")
        num1 = int(num1)
        num2 = input ("Ingresa el segundo número")
        num2 = int(num2)
        print ("El resultado de la división es:", num1/num2)

    elif opcion == "4":
        num1 = input("Ingresa el primer número")
        num1 = int(num1)
        num2 = input ("Ingresa el segundo número")
        num2 = int(num2)
        print ("El resultado de la suma es:", num1+num2)

    elif opcion == "5":
        num1 = input("Ingresa el primer número")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int (num2)
        print ("El resultado de la resta es:", num1-num2)

    elif opcion == "6":
        num1 = input("Ingresa el primer número")
        num1 = int(num1)
        num2 = input("Ingresa el segundo núnero")
        num2 = int(num2)
        print("El resultado de la potencia es:", num1**num2)

    elif opcion == "7":
        print("Gracias por tu estadía en la calculadora")
        break
    
    else:
        print("Elegiste la opción incorrecta. Vuelve a intentarlo")

print("------------------------------------------------")
print("--------------------GRACIAS---------------------")
print("------------------------------------------------")