valor = int(input("Digite o valor:\n"))
t_cupom = input("Tem cupom de desconto?:\n(S/N)")

if valor >100 and t_cupom == "s":
    NomeCumpon= input("dg codigo do cupom: ")
    if cod_cupom == "cupom_10":
        print(valor - valor/10)
    else: 
        print("cupom invalido ")
else:
    print(valor)



