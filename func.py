from validate_docbr import CPF
import os
import sqlite3
ValidateCpf = CPF()
banco = sqlite3.connect('banco_de_dados.db')
cursor = banco.cursor()

class register():
    def __init__(self):
        pass

    def UserRegister(self):
        os.system('cls')
        name = str(input('Digite o seu nome: '))
        idade = int(input("Digite a sua idade: "))
        cpf = input("Digite o seu cpf: ")
        if ValidateCpf.validate(cpf) == False:
            cpf = input('Digite um cpf valido: ')
            if ValidateCpf.validate(cpf) == False:
                os.system('cls')
                print('Voce digitou o CPF invalido')
                return
        user = input('Digite seu Usuario para login: ')
        os.system('cls')
        print("Seu Login foi gerado! Seu login e seu Usuario e sua senha e seu CPF")
        cursor.execute("INSERT INTO Usuarios VALUES(?, ?, ?, ?)", (name,idade,cpf,user))
        banco.commit()

class login():
    def __init__(self):
        pass
    
    def logar(self):
        os.system('cls')
        user = input("Digite o seu nome de Usuario : ")
        password = input("Digite a sua senha: ")
        row = cursor.execute("SELECT cpf FROM Usuarios WHERE user = ?", (user,)).fetchone()
        if password == row[0]:
            print('Voce logou com sucesso! \nquero achar um amor reciproco e verdadeira - Dripszin69')