import os
import json

with open('tarefas.json', 'r', encoding = 'utf-8') as arquivo:
    tarefas = json.load(arquivo)


barra = f'|{60*'-'}|'

def mostar_tarefas():
    print(barra)
    for i in range(len(tarefas['tarefas'])):
        print(f'| {i+1} - tarefa: {tarefas['tarefas'][i]} - Data: {tarefas['datas'][i]}')

def adicionar_tarefa():
    print(barra)
    tarefa = input('| Digite o nome da tarefa:')
    data = input('| Data: ')

    tarefas['tarefas'].append(tarefa)
    tarefas['datas'].append(data)

    with open('tarefas.json', 'w', encoding = 'utf-8') as arquivo:
        json.dump(tarefas, arquivo, indent = 4, ensure_ascii=False)

def remover_tarefa():
    print(barra)
    for i in range(len(tarefas['tarefas'])):
        print(f'| {i+1} - tarefa: {tarefas['tarefas'][i]} - Data: {tarefas['datas'][i]}')
        
    id_tarefa = int(input('| Digite o número da tarefa q deseja remover: '))
    if id_tarefa > 0: 
        tarefa = tarefas['tarefas'].pop(id_tarefa-1)
        tarefas['datas'].pop(id_tarefa-1)
        print(f'| Tarefa {tarefa} removida com sucesso!')
    else:
        print('| Índice inválido')

        with open('tarefas.json', 'w', encoding = 'utf-8') as arquivo:
            json.dump(tarefas, arquivo, indent = 4, ensure_ascii=False)

def menu():
    while True:
        os.system('cls')
        print(barra)
        print('| GERENCIADOR DE TAREFAS ')
        print(barra)
        print('| 1 - Mostar tarefas ')
        print('| 2 - Adicionar tarefa')
        print('| 3 - Removendo tarefa')
        print('| 4 - Sair')
        print(barra)
        try:
            opc = int(input('| Digite o número da opçao que deseja:'))
            if opc == 1:
                os.system('cls')
                mostar_tarefas()
                input('| Aperte ENTER para continuar')
            elif opc == 2:
                os.system('cls')
                adicionar_tarefa()
                input('| Aperte ENTER para continuar')
            elif opc == 3:
                os.system('cls')
                remover_tarefa()
                input('| Aperte ENTER para continuar')
            elif opc == 4:
                print('Saindo...')
                break
            else:
                print('Opção inválida!')
                input('| Aperte ENTER para continuar')
        except:
            print('| ERRO!! DIGITE UM NÚMERO VÁLIDO')
            input('| Aperte ENTER para continuar')

menu()