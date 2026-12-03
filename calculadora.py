numero1 = int(input("primeiro numero: "))
operacao = input("operador: ")
numero2 = int(input("segundo numero: "))

if operacao == "+":
    print(numero1 + numero2)
elif operacao == "-":
    print(numero1 - numero2)
elif operacao =="*":
    print(numero1 * numero2)
elif operacao == "/":
    if numero2 != 0:
        print(numero1 / numero2)
    else:
        print("Erro: Divisão por zero não é permitido.")
else:
    print("Operacao inválida.")
    resultado = None
    
    if resultado is not None:
        if resultado == int(resultado):
            print(int(resultado))
        else:
            print(f"{resultado:.2f}")
            
