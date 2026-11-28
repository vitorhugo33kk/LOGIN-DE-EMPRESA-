print("===================== LOGIN DE SITE DA EMPRESA =================================")
print("VAMOS CRIA SUA CONTA")
nome_usuario=input("DIGINTA SEU NOME DE USUARIO  =")
senha=(input("DIGINTA UM SENHA  ="))
print("SUA CONTA FOI PRO SISTEMA")

saldo=0

print("LOGIN DA EMPRESA NEXIO FLUX")
login=input("DIGINA SEU USUARIO =")
login_senha=(input("DIGINTA SUA SENHA ="))
if login==nome_usuario and login_senha==senha:



    print("VC ENTROU NA SUA CONTA DA EMPRESA")
else:
    print("ESSA CONTA NAO EXISTE")
while True:
 print("ESCOLHA AONDE QUER ENTRA")
 print("1 - SALDO SUA CONTA")
 print("2 - DECRICAO DO EMPRESA")
 print("3 - DEPOSINTAR NA SUA CONTA DA EMPRESA")
 print("4 - SAIR")
 opcao=input("DIGINTA UM NUMERO QUE VC QUER ENTRA =")

 if opcao=="1":
     print("seu saldo e {}".format(saldo))
 elif opcao=="2":
     print("sou novo nesse mundo de programacao ,sempre gostei, estou ")
 elif opcao=="3":
     valor = float(input("qual valor vc quer depositar  ="))
     saldo = saldo + valor
     print("NOVO SALDO ${}".format(saldo))
 elif opcao==("4"):
     print("sair")
     break