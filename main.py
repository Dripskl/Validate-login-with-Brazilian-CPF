from func import *
registro = register()
login = login()
while True:
    controle = int(input("1 - Login\n2 - Cadastro\n0 - Sair\n:"))
    if controle == 1:
        login.logar()
    elif controle == 2:
        registro.UserRegister()
    elif controle == 0:
        break