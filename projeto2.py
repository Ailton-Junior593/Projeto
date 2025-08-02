# Gerenciadopr de tarefas diarias




#tarefa é nome, descrição, prioridade e categoria




lista_tarefas = []




tarefa = {
          'nome': 'nome_da_tarefa',
          'descricao': 'descricao_tarefa',
          'prioridade': 'prioridade_tarefa',
          'categoria': 'categoria_tarefa',
          'situacao': False}




def adc_tarefa(nome_tarefa: str, descricao_tarefa: str, prioridade_tarefa: int, categoria_tarefa: int):
    tarefa = {}
    tarefa['nome'] = nome_tarefa
    tarefa['descricao'] = descricao_tarefa
    tarefa['prioridade'] = prioridade_tarefa
    tarefa['categoria'] = categoria_tarefa
    tarefa['situacao'] = False
    lista_tarefas.append(tarefa)












# nometarefa = input('Digite o nome da tarefa: ')
# descricaotarefa = input('Digite a descricao da tarefa: ')
# print('''
# 1 - Maxima
# 2 - Média
# 3 - Baixa
# ''')
# prioridadetarefa = int(input('Digite a prioridade da tarefa: '))
# print('''
# 1 - Profissional
# 2 - Pessoal
# 3 - Financeiro
# ''')
# categoriatarefa = int(input('Digite a categoria da tarefa: '))




# adc_tarefa(nometarefa,descricaotarefa,prioridadetarefa,categoriatarefa)
# print(lista_tarefas)








def listar_tarefas(lista_de_tarefas:list):
    for dicinario in lista_de_tarefas:
        print('-'*40)
        for chave, valor in dicinario.items():
            print(f'{chave} - {valor}')








def concluir_tarefas(lista_de_tarefas:list):
    for indice, valor in enumerate(lista_de_tarefas):
        print(f'Tarefa {indice+1}: {valor}')
    concluir = int(input('Qual tarefa deseja concluir: '))
    for indice, valor in enumerate(lista_de_tarefas):
        if concluir-1 == indice:
            valor['situacao']= True


def exibir_tarefa(lista_de_tarefas:list):
    lista_ordenadas = sorted(lista_de_tarefas, key=lambda item: item['prioridade'])
    return lista_ordenadas
   










def menu():
    while True:


        print('''
    1 - Para adicionar uma tarefa
    2 - Para listar uma tarefa
    3 - Para marcar como concluida uma tarefa
    4 - Para exibir a tarefa por prioridade
    5 - Sair
            ''')
        opcao = input('Digite uma das opções acima: ')
        if opcao == '1' :
            lista_dados = []
            lista_dados = [input('Digite o nome da tarefa'),input('Digite o nome da descrição da tarefa'),
                           int(input('Digite o nome da prioridade da tarefa')), int(input('Digite o nome da categoria'))]
            adc_tarefa(lista_dados[0],lista_dados[1],lista_dados[2],lista_dados[3])
        elif opcao == '2':
            listar_tarefas(lista_tarefas)
        elif opcao == '3':
            concluir_tarefas(lista_tarefas)
        elif opcao == '4':
            print(exibir_tarefa(lista_tarefas))
        elif opcao == '5':
            break
        else:
            print('Digite um numero novamente')
       


menu()

