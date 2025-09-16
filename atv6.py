idade = int(input("Digite sua idade:\n"))
estudante = input("É estudante?(s/n):\n")
if idade <6 or idade >60 and estudante == "s":
    print("passe livre")
else: 
    print("Precisa pagar")