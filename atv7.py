idade = int(input("qual sua idade?:\n"))
aconpanhado = input("voce esta aconpanhado?(S/N):\n")
ingresso = input("igresso e valido?(S/N)\n")

if idade >= 18 or aconpanhado == "S" and ingresso =="S":
    print("Pode entrar!!!")
else:
    print("entrada proibida")