
import time
import sys
import pickle


atv_lista = [1,2,3,4,5]



print("===== CALCULE SUA DIETA =====")


def escrever_texto(frase, atraso = 0.02):
    for letras in frase:
        sys.stdout.write(letras)
        #escreve a letra sem pular linhas
        sys.stdout.flush()
        #força a impressão imediata 
        time.sleep(atraso)




escrever_texto("""PARABÉNS!!! vc está tentando mudar de vida...\nAntes de começar é importante saber que você já é um vencedor por tomar esta inciativa!!!\n
Bom, o primeiro passo para montar a sua dieta é descobrir quantas calorias o seu corpo gasta para diariamente em repouso\n\n""", atraso =0.02)

escrever_texto("Antes de começar, você quer utilizar os dados salvos anteriormente ?\n\n [1] Sim\n [2] Não\n\n")

salvo_lista = [1, 2]
salvo = (int(input("Marque a opção escolhida:")))

while salvo not in salvo_lista:
    escrever_texto("Esta opção não existe, tente novamente!\n\n")
    salvo = (int(input("Marque a opção escolhida:")))

#dados salvos anteriormente
if salvo == 1:
    with open("dados.pkl", "rb") as arquivo:
        dados_importado = pickle.load(arquivo)
        print(dados_importado)

#novo input
elif salvo ==2:
    escrever_texto("Ok, vamos começar...\nResponda as perguntas abaixo:\n\n" )

    sexo_lista = [1, 2] 

    sexo = int(input("Qual é o seu sexo?\n\n[1] Masculino\n[2]Feminino\n "))
    while sexo not in sexo_lista:
        escrever_texto("Esta opção não existe, tente novamente!\n\n")
        sexo = int(input("Qual é o seu sexo?\n\n[1] Masculino\n[2]Feminino\n "))

    peso = float(input("Qual é o seu peso(kg)?\n"))
    altura = float(input("Qual é o sua altura(cm)?\n"))
    idade = int(input("Qual é a sua idade?\n "))

    dados  = [sexo,peso, altura, idade]

    with open("dados.pkl", "wb") as arquivo:
        pickle.dump( dados, arquivo)


#Inputs para usuários que ja tem dados salvos 


#  -- TAXA METABÓLICA BASAL -- 
if salvo == 1:

    peso1 = dados_importado[1]
    idade1 = dados_importado[3]
    altura1 = dados_importado[2]

    if dados_importado[0] == 1:


        escrever_texto("ok... você escolheu o sexo masculino, vamos calcular a sua taxa metabólica basal",atraso=0.02)

        tx1 = 10 * peso1 + 6.25 * altura1 - 5 * idade1 + 5

        escrever_texto("Para ter um resultado mais acertivo precisamos saber se você é ativo físicamente ou não\nResponda abaixo qual das opções mais se adequa a você:",atraso=0.02)

        atv = int(input("""Com qual regularidade você pratica atividade física?\n\n  [1]Sedentário (pouco ou nenhum exercício)\n  [2]Levemente ativo (1–3x/semana)\n  [3]Moderadamente ativo (3–5x/semana)\n  [4]Muito ativo (6–7x/semana)\n  [5]Extremamente ativo (trabalho físico pesado + treino intenso)\n\nQual das opções acima mais se adequa a você?\n\nMarque a opção escolhida:"""))
    
        while atv not in atv_lista:
            escrever_texto("Opção inválida, tente novamente!!")
            atv = int(input("""Com qual regularidade você pratica atividade física?\n\n  [1]Sedentário (pouco ou nenhum exercício)\n  [2]Levemente ativo (1–3x/semana)\n  [3]Moderadamente ativo (3–5x/semana)\n  [4]Muito ativo (6–7x/semana)\n  [5]Extremamente ativo (trabalho físico pesado + treino intenso)\n\nQual das opções acima mais se adequa a você?\n\nMarque a opção escolhida:"""))
    
        if atv == 1:
            escrever_texto("Ok, atualmente você é SEDENTÁRIO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx1 * 1.2))
            resultado = tx1 * 1.2
        elif atv == 2:
            escrever_texto("Ok, atualmente você é LEVEMENTE ATIVO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx1 * 1.375))
            resultado = tx1 * 1.375
        elif atv == 3:
            escrever_texto("Ok, atualmente você é MODERADAMENTE ATIVO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx1 * 1.55))
            resultado = tx1 * 1.55
        elif atv == 4:
            escrever_texto("Ok, atualmente você é MUITO ATIVO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx1 * 1.725))
            resultado = tx1 * 1.725
        elif atv == 5:
            escrever_texto("Ok, atualmente você é EXTREMAMENTE ATIVO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx1 * 1.9))
            resultado = tx1 * 1.9

    

# FEMININO

    elif dados_importado[0] == 2 :
        escrever_texto("ok... você escolheu o sexo feminino, vamos calcular a sua taxa metabólica basal",atraso=0.02)

        tx2 = 10 * peso1 + 6.25 * altura1 - 5 * idade1 - 161

        atv = int(input("""Com qual regularidade você pratica atividade física?\n\n  [1]Sedentário (pouco ou nenhum exercício)\n  [2]Levemente ativo (1–3x/semana)\n  [3]Moderadamente ativo (3–5x/semana)\n  [4]Muito ativo (6–7x/semana)\n  [5]Extremamente ativo (trabalho físico pesado + treino intenso)\n\nQual das opções acima mais se adequa a você?\n"""))
        while atv not in atv_lista:
            escrever_texto("Opção inválida, tente novamente!!")
            atv = int(input("""Com qual regularidade você pratica atividade física?\n\n  [1]Sedentário (pouco ou nenhum exercício)\n  [2]Levemente ativo (1–3x/semana)\n  [3]Moderadamente ativo (3–5x/semana)\n  [4]Muito ativo (6–7x/semana)\n  [5]Extremamente ativo (trabalho físico pesado + treino intenso)\n\nQual das opções acima mais se adequa a você?\n \nMarque a opção escolhida:"""))
    
        if atv == 1:
            escrever_texto("Ok, atualmente você é SEDENTÁRIO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx2 * 1.2))
            resultado = tx2 * 1.2
        elif atv == 2:
            escrever_texto("Ok, atualmente você é LEVEMENTE ATIVO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx2 * 1.375))
            resultado = tx2 * 1.375
        elif atv == 3:
            escrever_texto("Ok, atualmente você é MODERADAMENTE ATIVO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx2 * 1.55))
            resultado = tx2 * 1.55
        elif atv == 4:
            escrever_texto("Ok, atualmente você é MUITO ATIVO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx2 * 1.725))
            resultado = tx2 * 1.725
        elif atv == 5:
            escrever_texto("Ok, atualmente você é EXTREMAMENTE ATIVO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx2 * 1.9))
            resultado = tx2 * 1.9
    
# Inputs para novos usuários 

elif salvo == 2:

# MASCULINO

    if sexo == 1:


        escrever_texto("ok... você escolheu o sexo masculino, vamos calcular a sua taxa metabólica basal",atraso=0.02)

        tx1 = 10 * peso + 6.25 * altura - 5 * idade + 5

        escrever_texto("Para ter um resultado mais acertivo precisamos saber se você é ativo físicamente ou não\nResponda abaixo qual das opções mais se adequa a você:",atraso=0.02)

        atv = int(input("""Com qual regularidade você pratica atividade física?\n\n  [1]Sedentário (pouco ou nenhum exercício)\n  [2]Levemente ativo (1–3x/semana)\n  [3]Moderadamente ativo (3–5x/semana)\n  [4]Muito ativo (6–7x/semana)\n  [5]Extremamente ativo (trabalho físico pesado + treino intenso)\n\nQual das opções acima mais se adequa a você?\n\nMarque a opção escolhida:"""))
    
        while atv not in atv_lista:
            escrever_texto("Opção inválida, tente novamente!!")
            atv = int(input("""Com qual regularidade você pratica atividade física?\n\n  [1]Sedentário (pouco ou nenhum exercício)\n  [2]Levemente ativo (1–3x/semana)\n  [3]Moderadamente ativo (3–5x/semana)\n  [4]Muito ativo (6–7x/semana)\n  [5]Extremamente ativo (trabalho físico pesado + treino intenso)\n\nQual das opções acima mais se adequa a você?\n\nMarque a opção escolhida:"""))
    
        if atv == 1:
            escrever_texto("Ok, atualmente você é SEDENTÁRIO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx1 * 1.2))
            resultado = tx1 * 1.2
        elif atv == 2:
            escrever_texto("Ok, atualmente você é LEVEMENTE ATIVO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx1 * 1.375))
            resultado = tx1 * 1.375
        elif atv == 3:
            escrever_texto("Ok, atualmente você é MODERADAMENTE ATIVO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx1 * 1.55))
            resultado = tx1 * 1.55
        elif atv == 4:
            escrever_texto("Ok, atualmente você é MUITO ATIVO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx1 * 1.725))
            resultado = tx1 * 1.725
        elif atv == 5:
            escrever_texto("Ok, atualmente você é EXTREMAMENTE ATIVO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx1 * 1.9))
            resultado = tx1 * 1.9

    

# FEMININO

    elif sexo == 2 :
        escrever_texto("ok... você escolheu o sexo feminino, vamos calcular a sua taxa metabólica basal",atraso=0.02)

        tx2 = 10 * peso + 6.25 * altura - 5 * idade - 161

        atv = int(input("""Com qual regularidade você pratica atividade física?\n\n  [1]Sedentário (pouco ou nenhum exercício)\n  [2]Levemente ativo (1–3x/semana)\n  [3]Moderadamente ativo (3–5x/semana)\n  [4]Muito ativo (6–7x/semana)\n  [5]Extremamente ativo (trabalho físico pesado + treino intenso)\n\nQual das opções acima mais se adequa a você?\n"""))
        while atv not in atv_lista:
            escrever_texto("Opção inválida, tente novamente!!")
            atv = int(input("""Com qual regularidade você pratica atividade física?\n\n  [1]Sedentário (pouco ou nenhum exercício)\n  [2]Levemente ativo (1–3x/semana)\n  [3]Moderadamente ativo (3–5x/semana)\n  [4]Muito ativo (6–7x/semana)\n  [5]Extremamente ativo (trabalho físico pesado + treino intenso)\n\nQual das opções acima mais se adequa a você?\n \nMarque a opção escolhida:"""))
    
        if atv == 1:
            escrever_texto("Ok, atualmente você é SEDENTÁRIO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx2 * 1.2))
            resultado = tx2 * 1.2
        elif atv == 2:
            escrever_texto("Ok, atualmente você é LEVEMENTE ATIVO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx2 * 1.375))
            resultado = tx2 * 1.375
        elif atv == 3:
            escrever_texto("Ok, atualmente você é MODERADAMENTE ATIVO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx2 * 1.55))
            resultado = tx2 * 1.55
        elif atv == 4:
            escrever_texto("Ok, atualmente você é MUITO ATIVO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx2 * 1.725))
            resultado = tx2 * 1.725
        elif atv == 5:
            escrever_texto("Ok, atualmente você é EXTREMAMENTE ATIVO...\nSendo assím a sua taxa metabólica basal é de {:.0f} calorias por dia ".format(tx2 * 1.9))
            resultado = tx2 * 1.9
    


#  -- ESCOLHA DO OBJETIVO -- 


escrever_texto("Ótimo, agora que você descobiriu o valor da sua taxa metabólica basal está na hora de ajustarmos para o seu objetivo...\n")

aj_lista  = [1,2,3]

aj = int(input("Qual é o seu obejtivo?\n\n  [1] Perder gordura\n  [2] Ganhar massa muscular\n  [3] Manter o peso\n\nMarque a oção escolhida:"))

while aj not in aj_lista:
    escrever_texto("Dado invalido, tente novamente!!")
    aj = int(input("Qual é o seu obejtivo?\n\n  [1] Perder gordura\n  [2] Ganhar massa muscular\n  [3] Manter o peso\n\nMarque a oção escolhida:"))


#PERDER GORDURA

if aj == 1:
    escrever_texto("""Você escolheu a opção 1 (perder gordura), agora vamos ajustar as suas calorias de acordo com o seu obejetivo.
Para ser mais acertivo ao calcular as suas calorias você deve escolher a porcentagem de calorias que deseja retirar, sendo elas as opções mais seguras e recomendadas.
  [1] 5%\n  [2] 10%\n  [3] 15%\n  [4] 20% (ideal)\n\n """)
    
    op1_lista = [1,2,3,4]
    op1 = int(input(" selecione a porcentagem de gordura que você deseja retirar:"))

    while op1 not in op1_lista:
        escrever_texto("Dado invalido, tente novamente!!")
        op1 = int(input(" selecione a porcentagem de gordura que você deseja retirar:"))

    if op1 == 1:
        result1 = resultado - (resultado * 0.05)
    elif op1 == 2:
        result1 = resultado - (resultado * 0.10)
    elif op1 == 3:
        result1 = resultado - (resultado * 0.15)
    elif op1 == 4:
        result1 = resultado - (resultado * 0.20)

    escrever_texto("o total de calorias que você deve consumir para perder gordura  é de {} calorias dirárias".format(result1))

#GANHAR MASSA

elif aj == 2:
    escrever_texto("""Você escolheu a opção 2 (Ganhar massa muscular), agora vamos ajustar as suas calorias de acordo com o seu obejetivo.
Para ser mais acertivo ao calcular as suas calorias você deve escolher a quantidade de calorias para ser adicionadas, sendo elas as opções recomendadas para ganhar massa de uma forma segura.
  [1] 200 kcal(Para pessoas mais avançadas)\n  [2] 300 kcal(para pessoas intermediáras)\n  [3] 400 kcal(Para pessoas iniciantes)""")
    
    op1_lista = [1,2,3]
    op1 = int(input("selecione a quantidade de calorias que deseja adicionar:"))

    while op1 not in op1_lista:
        escrever_texto("Dado invalido, tente novamente!!")
        op1 = int(input("selecione a quantidade de calorias que deseja adicionar:"))

    if op1 == 1:
        result1 = resultado + 0.200
    elif op1 == 2:
        result1 = resultado + 0.300
    elif op1 == 3:
        result1 = resultado + 0.400
    
    escrever_texto("o total de calorias que você deve consumir para ganhar massa muscular sem perder corgura é de {}calorias diárias ".format(result1))

#MANTER PESO

elif aj == 3:
    escrever_texto("Você escolheu a opção 3(manter peso) então suas calorias permaneceram {}".format(resultado))
