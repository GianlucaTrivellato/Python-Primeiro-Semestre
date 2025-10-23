import os                     #Para excluir arquivlos
import sys                    #Importa o comando para parar o programa se o usuário digitar 0.
from datetime import datetime #Para importar o comando que captura a data e hora das operações realizadas na conta.
now = datetime.now()          #Para capturar a data e hora das operações realizadas na conta.

#Menu de opções:
print("Bem-vindo ao banco QuemPoupaTem!")
print("Opções:")
print()
print("1 - Novo Cliente")     #criarCliente()
print("2 - Apagar Cliente")   #apagarCliente()
print("3 - Débito")           #debito()
print("4 - Depósito")         #deposito()
print("5 - Saldo")            #mostraSaldo()
print("6 - Extrato")          #extrato()
print()
print("0 - Sair")
op = (input("Digite que opção deseja executar: "))

#Para fazer o loop do menu. Essa função será chamada no fim de cada função até que o usuário digite 0.
def menu():
    print("Opções:")
    print()
    print("1 - Novo Cliente")     #criarCliente()
    print("2 - Apagar Cliente")   #apagarCliente()
    print("3 - Débito")           #debito()
    print("4 - Depósito")         #deposito()
    print("5 - Saldo")            #mostraSaldo()
    print("6 - Extrato")          #extrato
    print()
    print("0 - Sair")
    op = (input("Digite que opção deseja executar: "))
    print()

    #op = opção a ser selecionada pelo cliente:
    if op == "1":
        criarCliente()
    
    elif op == "2":
        apagarCliente()
    
    elif op == "3":
        debito()

    elif op == "4":
        deposito()
    elif op == "5":
        mostraSaldo()
    elif op == "6":
        extrato()

    elif op == "0":
        sys.exit()

    #Caso algum outro comando seja digitado.
    else:
        print("Comando inválido. Tente novamente.")
        menu()


def criarCliente():
    nome, cpf, tipo_de_conta, valor_inicial, senha = input("Para criar a conta insira - Nome, CPF, tipo de conta (Conta Sálario, Comum ou Plus), o valor inicial e uma senha: ").split(" ")   #Dados do usuário.
    cliente = open(cpf+".txt", "a")        #Um arquivo .txt é criado para cada usuário digita e fica com o CPF gravado como nome.
    cliente.write("Nome: "+ nome)          #Informações gravadas dentro do arquivo.
    cliente.write("\nCPF: "+ cpf)
    cliente.write("\nTipo de conta: "+ tipo_de_conta)
    cliente.write("\nSaldo: "+ valor_inicial)
    cliente.write("\nSenha: "+ senha)
    cliente.close()
    print("Conta criada.")
    print() #Pular linha.
    menu()  #Chama novamente o menu.
    print()

lista = []   #Lista que irá receber o conteúdo do arquivo para a próxima função.
def apagarCliente(): #Função para apagar o Cliente pelo cpf.
    global lista
    cpf = input("Digite o CPF: ")  #CPF é digitado.
    try: #O Try serve para que não dê erro na função caso o Cpf esteja errado, uma vez que o nome do arquivo possui o Cpf do cliente e se estiver errado ele não irá encontrar o arquivo que deve abrir.
        cliente = open(cpf+".txt", "r")
        ler = cliente.readlines()
        cliente.close()
        for line in ler: #Esse For serve para remover o "\n".
            line = line.replace("\n", "") #Substitui  o "\n" por um espaço em branco.
            lista.append(line) #Adiciona o conteúdo do arquivo para a lista.
        
        if cpf in lista[1]:   #Checa se o cpf está no arquivo, se estiver:
            os.remove(cpf+".txt")  #Remove a conta do cliente.
            os.remove(cpf+"_extrato.txt") #Remove o arquivo que salva as operações realizadas na conta do cliente.
            print("Conta deletada.")
            print()
            menu() #Chama o menu.
            return False  #Para o For não ficar em loop.
    except: #Avisa o cliente que o Cpf está errado e chama o menu novamente.
        print()
        print("CPF inválido, tente novamente.")
        print()
        menu()


lista2 = []    #Lista quer irá receber o conteúdo do arquivo para a próxima função.
def debito():  #Função para o cliente fazer o débito.
    global lista2
    cpf, senha = input("Digite CPF e senha: ").split(" ")  #Entra com CPF e senha.
    try: #O Try serve para que não dê erro na função caso o Cpf esteja errado, uma vez que o nome do arquivo possui o Cpf do cliente e se estiver errado ele não irá encontrar o arquivo que deve abrir.
        cliente = open(cpf+".txt", "r")
        ler = cliente.readlines() #Conteúdo é escrito dentro da variável "ler".
        cliente.close()

        for line in ler:   #Esse For serve para remover o "\n".
            line = line.replace("\n", "")   #Substitui  o "\n" por um espaço em branco.
            lista2.append(line)   #A lista recebe o conteúdo do arquivo e sem "\n".

        if cpf in lista2[1]:        #Checa se o cpf está na lista, se estiver:
            if senha in lista2[4]:  #Checa se a senha está na lista, se estiver:
                #Para ler a quarta linha do arquivo (Onde fica o Saldo):
                cliente = open(cpf+".txt", "r")
                linha = cliente.readlines()[3]  #Lê a quarta linha do arquivo (Quarta linha do arquivo, porém a contagem começa em 0, por isso lê-se a terceira linha).
                linha4 = linha.split(" ")  #Linha4 é a quarta linha do arquivo (Mas na ordem da lista é a terceira, pois a lista começa em 0), foi separada com o comando "split" para ser usado apenas o valor numérico.
                saldo = linha4[1]    #O valor númerico é o segundo elemento da lista, ele é atribuído a variável "saldo".
                saldo = float(saldo) #Passado para float.
                cliente.close()
            else: #Caso a senha esteja errada.
                print("Senha inválida. Tente novamente.") #Caso a senha esteja errada.
                debito() #Chama a função novamente para que o usuário possa digitar a senha certa. Se repete até que a senha esteja certa.
        else: #Caso o cpf esteja errado.
            print("CPF inválido. Tente novamente.") #Caso o Cpf esteja errado.
            debito() #Chama a função novamente para que o usuário possa digitar o cpf certa. Se repete até que o cpf esteja certo.

        if ("Salário" or "salário") in lista2[2]: #Caso a conta seja salário:
            valor = float(input("Digite o valor do débito: "))  #Valor que o usuário quer debitar.
            total = saldo - (valor + (valor*0.05))  #O valor é somado com o valor que ja havia na conta.
            tarifa = valor*0.05 #Salva o valor da tarifa para que possa ser usada na função extrato().
            if total < 0: #Conta salário não permite saldo negativo.
                print("Não foi possivel fazer o débito, o seu saldo não pode ficar negativo. Tente novamente.") #Mensagem de erro para o cliente.
                print() #Pula linha.
                debito() #Chama a função novamente para o cliente fazer um débito válido.
            total = str(total)  #Transformado em string para poder ser escrito dentro do arquivo.
            valor_final = "Saldo: "+ total #O novo saldo sera passado para esta variavel.
            lista2[3] = valor_final #Transforma o elemento [3] da lista no que será o saldo atualizado.
            cliente.close()
            os.remove(cpf+".txt")   #Remove o arquivo velho.
            cliente = open(cpf+".txt", "a") #Um arquivo atualizado é criado.
            cliente.write(lista2[0]+"\n")   #Cada elemento da lista é escrito dentro do arquivo atualizado.
            cliente.write(lista2[1]+"\n")
            cliente.write(lista2[2]+"\n")
            cliente.write(lista2[3]+"\n")
            cliente.write(lista2[4]+"\n")
            cliente.close()
            salva_dados = open(cpf+"_extrato.txt", "a")  #Um arquivo é criado para armazenar os dados que serão necessários na função extrato().
            data_do_deposito = "%d-%d-%d %d:%d" % (now.year, now.month, now.day, now.hour, now.minute)  #Data é salva na variavel.
            mostrar_valor = "- %.2f Tarifa: %.2f  Saldo: %s"% (valor, tarifa, total)  #Horário é salvo na variavel.
            salva_dados.write("\n"+data_do_deposito) #Data é escrita no arquivo.
            salva_dados.write(" "+mostrar_valor)     #Horário é escrito no arquivo.
            salva_dados.close()
            print("Débito de %.2f R$ feito."% valor) #Avisa o cliente que a operação foi realizada com sucesso.
            print() #Pula linha.
            menu() #Chama o menu.
            print() #Pula linha.
            return False  #Para o For não ficar em loop.
        elif ("Comum" or "comum") in lista2[2]: #Caso a conta seja comum:
            valor = float(input("Digite o valor do débito: "))  #Valor que o usuário quer debitar.
            total = saldo - (valor + (valor*0.03))  #O valor é somado com o valor que ja havia na conta.
            tarifa = valor*0.03 #Salva o valor da tarifa para que possa ser usada na função extrato().
            if total < -500: #Conta Comum não permite saldo menor do que 500.00R$.
                print("Não foi possivel fazer o débito, o seu saldo não pode ficar negativo. Tente novamente.")
                print() #Pula linha
                debito() #Chama a função novamente.
            total = str(total)  #Transformado em string para poder ser escrito dentro do arquivo.
            valor_final = "Saldo: "+ total #O novo saldo sera passado para esta variavel.
            lista2[3] = valor_final #Troca o valor do terceiro elemento da lista (Onde esta o saldo do cliente) pelo valor atualizado.
            cliente.close()
            os.remove(cpf+".txt") #O antigo arquivo é apagado.
            cliente = open(cpf+".txt", "a") #Um arquivo atualizado é criado.
            cliente.write(lista2[0]+"\n")   #Cada linha é escrita em um novo arquivo.
            cliente.write(lista2[1]+"\n")
            cliente.write(lista2[2]+"\n")
            cliente.write(lista2[3]+"\n")
            cliente.write(lista2[4]+"\n")
            cliente.close()
            salva_dados = open(cpf+"_extrato.txt", "a")  #Um arquivo é criado para armazenar os dados que serão necessários na função extrato().
            data_do_deposito = "%d-%d-%d %d:%d" % (now.year, now.month, now.day, now.hour, now.minute)  #Data é salva na variavel.
            mostrar_valor = "- %.2f Tarifa: %.2f  Saldo: %s"% (valor, tarifa, total)  #Horário é salvo na variavel.
            salva_dados.write("\n"+data_do_deposito) #Data é escrita no arquivo.
            salva_dados.write(" "+mostrar_valor)     #Horário é escrito no arquivo.
            salva_dados.close()
            print("Débito de %.2f R$ feito."% valor) #Avisa o cliente que a operação foi realizada com sucesso.
            print() #Pula linha.
            menu() #Chama o menu.
            print() #Pula linha.
            return False  #Para o For não ficar em loop.
        elif ("Plus" or "plus") in lista2[2]:  #Caso a conta seja Plus:
            valor = float(input("Digite o valor do débito: "))  #Valor que o usuário quer debitar.
            total = saldo - (valor + (valor*0.01))  #O valor é somado com o valor que ja havia na conta.
            tarifa = valor*0.01 #Salva o valor da tarifa para que possa ser usada na função extrato().
            if total < -5000: #Conta Comum não permite saldo menor do que 5000.00R$.
                print("Não foi possivel fazer o débito, o seu saldo não pode ficar negativo. Tente novamente.")
                print() #Pula linha.
                debito() #Chama a função de novo para o cliente fazer o débito correto.
            total = str(total)  #Transformado em string para poder ser escrito dentro do arquivo.
            valor_final = "Saldo: "+ total #O novo saldo sera passado para esta variavel.
            lista2[3] = valor_final #Troca o valor do terceiro elemento da lista (Onde esta o saldo do cliente) pelo valor atualizado.
            cliente.close()
            os.remove(cpf+".txt") #O antigo arquivo é apagado.
            cliente = open(cpf+".txt", "a") #Um arquivo atualizado é criado.
            cliente.write(lista2[0]+"\n")   #Cada elemento da lista é escrito no arquivo atualizado.
            cliente.write(lista2[1]+"\n")
            cliente.write(lista2[2]+"\n")
            cliente.write(lista2[3]+"\n")
            cliente.write(lista2[4]+"\n")
            cliente.close()
            salva_dados = open(cpf+"_extrato.txt", "a")  #Um arquivo é criado para armazenar os dados que serão necessários na função extrato().
            data_do_deposito = "%d-%d-%d %d:%d" % (now.year, now.month, now.day, now.hour, now.minute)  #Data é salva na variavel.
            mostrar_valor = "- %.2f Tarifa: %.2f  Saldo: %s"% (valor, tarifa, total)  #Horário é salvo na variavel.
            salva_dados.write("\n"+data_do_deposito) #Data é escrita no arquivo.
            salva_dados.write(" "+mostrar_valor)     #Horário é escrito na arquivo.
            salva_dados.close()
            print("Débito de %.2f R$ feito."% valor) #Avisa o cliente que a operação foi realizada com sucesso.
            print() #Pula linha
            menu()  #Chama o menu.
            print() #Pula linha.
            return False  #Para o For não ficar em loop.
    except: #Avisa o cliente que o Cpf está errado e chama o menu novamente.
        print()
        print("CPF inválido, tente novamente.")
        print()
        menu()


lista3 = [] #Lista que recebe o conteúdo do arquivo na próxima função.
def deposito(): #Função para o cliente fazer o depósito.
    global lista3
    cpf = input("Digite seu CPF: ") #Usuário digita o Cpf.
    try: #O Try serve para que não dê erro na função caso o Cpf esteja errado, uma vez que o nome do arquivo possui o Cpf do cliente e se estiver errado ele não irá encontrar o arquivo que deve abrir.
        cliente = open(cpf+".txt", "r") #Arquivo aberto pelo cpf.
        ler = cliente.readlines()       #Conteúdo do arquivo salvo em "ler".
        cliente.close()

        for line in ler: #Esse For serve para remover o "\n".
            line = line.replace("\n", "") #Substitui  o "\n" por um espaço em branco.
            lista3.append(line) #Cada linha é adicionada a lista.

        if cpf in lista3[1]: #Checa se o cpf está na lista, se estiver:
            if "Saldo: " in lista3[3]: #Para achar o local do saldo:
                cliente = open(cpf+".txt", "r") #Abre o arquivo.
                linha = cliente.readlines()[3] #Lê a quarta linha do arquivo (Onde fica o saldo).
                linha3 = linha.split(" ") #Separa cada elemento da lista pelos espaços.
                saldo = linha3[1] #O segundo elemento da lista é o valor do saldo. Ele é atribuído a variável "saldo".
                saldo = float(saldo) #Passado para Float.
                cliente.close()
                valor = float(input("Digite o valor do depósito: "))  #Valor que o usuário quer depositar.
                total = (saldo) + valor  #O valor é somado com o valor que ja havia na conta.
                total = str(total)  #Transformado em string para poder ser escrito dentro do arquivo.
                valor_final = "Saldo: "+ total #O novo saldo sera passado para esta variavel. 
                lista3[3] = valor_final #Troca o valor do terceiro elemento da lista (Onde esta o saldo do cliente) pelo valor atualizado.
                cliente.close()
                os.remove(cpf+".txt") #Remove o arquivo desatualizado.
                cliente = open(cpf+".txt", "a") #Cria um arquivo com a informação atualizada.
                cliente.write(lista3[0]+"\n") #Cada elemento da lista é escrito no arquivo em uma linha diferente.
                cliente.write(lista3[1]+"\n")
                cliente.write(lista3[2]+"\n")
                cliente.write(lista3[3]+"\n")
                cliente.write(lista3[4]+"\n")
                cliente.close()
                salva_dados = open(cpf+"_extrato.txt", "a")  #Um arquivo é criado para armazenar os dados que serão necessários na função extrato().
                data_do_deposito = "%d-%d-%d %d:%d" % (now.year, now.month, now.day, now.hour, now.minute)  #Data é salva na variavel.
                mostrar_valor = "+ %.2f Tarifa: 0.00  Saldo: %s"% (valor, total)  #Horário é salvo na variavel.
                salva_dados.write("\n"+data_do_deposito)  #Data é escrita no arquivo.
                salva_dados.write(" "+mostrar_valor)      #Horário é escrito no arquivo.
                salva_dados.close()
                print("O depósito de %.2f R$ foi feito." % valor)
                print() #Pula linha.
                menu() #Chama o menu.
                print() #Pula linha.
                return False  #Para o For não ficar em loop.
    except: #Avisa o cliente que o Cpf está errado e chama o menu novamente.
        print()
        print("CPF inválido, tente novamente.")
        print()
        menu()

lista4 = []
def mostraSaldo(): #Função que mostra o saldo da conta do cliente.
    global lista4
    cpf, senha = input("Digite CPF e senha: ").split(" ")  #Entra com CPF e senha.
    try: #O Try serve para que não dê erro na função caso o Cpf esteja errado, uma vez que o nome do arquivo possui o Cpf do cliente e se estiver errado ele não irá encontrar o arquivo que deve abrir.
        cliente = open(cpf+".txt", "r") #Abre o arquivo com as informações do cliente.
        ler = cliente.readlines() #Conteúdo é escrito dentro da variável "ler".
        cliente.close()

        for line in ler: #Esse For serve para remover o "\n".
            line = line.replace("\n", "") #Troca o "\n" por um espaço em branco.
            lista4.append(line) #A lista recebe o conteúdo do arquivo e sem "\n".
    
        if cpf in lista4[1]:  #Checa se o cpf está na lista, se estiver:
            if senha in lista4[4]:  #Checa se a senha está na lista, se estiver:
                print() #Pula linha para facilitar leitura.
                print(lista4[3]+" R$") #Mostra o saldo na conta do cliente na tela.
                print() #Pula linha para facilitar leitura.
                menu() #Chama o menu.
            else: #Caso a senha esteja errada.
                print("Senha inválida. Tente novamente.")
                menu() #Chama a funçao de novo até que a senha esteja certa.
    except: #Avisa o cliente que o Cpf está errado e chama o menu novamente.
        print()
        print("CPF inválido, tente novamente.")
        print()
        menu()

lista5 = []  #Lista que irá receber o conteúdo do arquivo da próxima função.
def extrato():   #Função que mostra o extrato da conta.
    global lista5
    cpf, senha = input("Digite CPF e senha: ").split(" ")  #Entra com CPF e senha.
    try: #O Try serve para que não dê erro na função caso o Cpf esteja errado, uma vez que o nome do arquivo possui o Cpf do cliente e se estiver errado ele não irá encontrar o arquivo que deve abrir.
        cliente = open(cpf+".txt", "r") #Abre o arquivo com as informações do cliente.
        ler = cliente.readlines() #Conteúdo é escrito dentro da variável "ler".
        cliente.close()

        for line in ler: #Esse For serve para remover o "\n".
            line = line.replace("\n", "") #Troca p "\n" por " ".
            lista5.append(line) #A lista recebe o conteúdo do arquivo e sem "\n".

        if cpf in lista5[1]:  #Checa se o cpf está na lista, se estiver:
            if senha in lista5[4]:  #Checa se a senha está na lista, se estiver:
                print(lista5[0]) #Printa o nome.
                print(lista5[1]) #Printa o Cpf.
                print(lista5[2]) #Printa o tipo da conta
                salva_dados = open(cpf+"_extrato.txt", "r") #Abre o arquivo em que as operações realizadas na conta foram salvas.
                ler = salva_dados.readlines() #Salva o conteúdo do arquivo em "ler".
                salva_dados.close()
                for line in ler: #Lê cada operação que foi realizada.
                    print(line) #Printa cada operção em uma linha.
                print() #Pula linha para facilitar leitura.
                menu() #Chama o menu.
            else: #Caso a senha esteja errada.
                print("Senha inválida. Tente novamente.")
                menu() #Chama a função novamente.
    except: #Avisa o cliente que o Cpf está errado e chama o menu novamente.
        print()
        print("CPF inválido, tente novamente.")
        print()
        menu()

#Para fazer o Menu funcionar:
if op == "1":
    criarCliente()

elif op == "2":
    apagarCliente()

elif op == "3":
    debito()

elif op == "4":
    deposito()
elif op == "5":
    mostraSaldo()
elif op == "6":
    extrato()

elif op == "0":
    sys.exit()

else: #Caso algum outro comando seja digitado.
    print() #Pula linha para facilitar leitura.
    print("Comando inválido. Tente novamente.")
    print() #Pula linha para facilitar leitura.
    menu()