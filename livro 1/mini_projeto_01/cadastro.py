print("Iniciando cadastro")

nome_cliente = input("Digite seu nome: ")
telefone = input("Digite seu numero de contato: ")
cadastro_ativo = False
telefone_preenchido = telefone != ""
nome_preenchido = nome_cliente != ""
cadastro_completo = nome_preenchido and telefone_preenchido
confirmar_cadastro = ""

if nome_cliente == "":
    print("Nome não preenchido")
elif telefone == "":
    print("Telefone não preenchido")
else:
    confirmar_cadastro = input("Confirmar cadastro? (S/N)")
    if confirmar_cadastro == "S":
        cadastro_ativo = True
    else:
        cadastro_completo = False and cadastro_completo = True




print (f"Cadastro completo = {cadastro_completo} | cadastro ativo = {cadastro_ativo}")




