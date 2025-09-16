login = input("usuario:\n")
senha = input("senha:\n")

if login == "admin" and senha == "1234":
    print("Acesso permitido.")
else:
    print("usuario ou senha invalidos")