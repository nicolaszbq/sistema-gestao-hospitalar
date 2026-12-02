#Estou adicionando esses comentarios, pois nao sei como será feita a correção do código
#visto que as aulas praticamente acabaram. Então não sei se você irá ler o código, ou pedir para alguma IA revisar.

#Eu so importei isso para usar a fila
from collections import deque
#Aqui, esse import e apenas para limpar o terminal, para ficar mais bonito
import os


#Essa função é utilizada para pegar um nó filho de um nó pai, e retornar o nó filho, caso ele exista, ou None caso não exista.
# Ela ficava la em baixo, junto com as outras funções da arvore. Mas, tive que colocar ela aqui, pois a função de carregar dados, precisa dela para funcionar.
# Essa função é boa, pois ela permite pegar qualquer tipo de nó filho, se voce tiver a classe do nó pai.
def pegar_no_filho(no, valor):
    if no is None:
        return None

    if no.nome.lower() == valor.lower():
        return no

    for sub in no.subcategorias:
        if sub.nome.lower() == valor.lower():
            return sub
    return None

#Constante que armazena o nome do arquivo onde os dados serão salvos e carregados.
ARQUIVO = "dados_sistema.txt"

#Essa classe é utilizada para criar os nós da árvore, que representam as especialidades e os casos.
class No:
    def __init__(self, nome):
        self.nome = nome
        #Eu preferi por utilizar um array de subcategorias, pois assim, eu achei mais facil de entender o que acontece
        #Além de que, faz com que a árvore se pareça mais com uma estrutura de pastas, onde cada pasta pode ter várias subpastas.
        #Tambem facilita adicionar dados, pois eu não vou ter que usar "esquerda" e "direita" para adicionar os nós, e sim apenas adicionar no array de subcategorias.
        self.subcategorias = []


#Na sala de aula, o professor tinha falado sobre não utilizar o modo de leitura "w" para adicionar dados ao .txt
#porém, eu preferi manter o modo "w" para sobrescrever o arquivo, pois o sistema, basicamente, altera os dados apenas na lista, pilha, fila e arvore que estao no codigo
#e no final, se o usuario quiser, ele salva essas alterações no arquivo, sobrescrevendo oque estava la. Afinal, o usuario pode ter deletado alguma informação -
#e para deletar alguma informação do arquivo, é necessário sobrescrever o arquivo com os dados atualizados, pois nao existe uma forma de deletar uma linha especifica do arquivo, sem sobrescrever o arquivo inteiro.
def salvar_dados():
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        for f in fila_pacientes:
            arquivo.write("FILA|"+f["id"]+"|"+f["nome"]+"|"+f["prioridade"]+"\n")
        for p in pilha_prontuarios:
            arquivo.write("PILHA|"+p["id"]+"|"+p["paciente"]+"|"+p["procedimento"]+"\n")
        for l in pacientes_internados:
            arquivo.write("LISTA|"+l["id"]+"|"+l["nome"]+"|"+l["leito"]+"|"+l["status"]+"\n")
        for esp_no in arvore_clinica_geral.subcategorias:
            if len(esp_no.subcategorias) == 0:
                arquivo.write("ARVORE|"+arvore_clinica_geral.nome+"|"+esp_no.nome+"\n")
            for caso_no in esp_no.subcategorias:
                arquivo.write("ARVORE|"+arvore_clinica_geral.nome+"|"+esp_no.nome+"|"+caso_no.nome+"\n")
def checar_file():
    if os.path.exists(ARQUIVO):
        return True
    return False

#Aqui, eu crio as estruturas de dados que serão utilizadas no sistema, 
# e inicializo os IDs das estruturas de dados, para que eles não comecem do 0,
# e sim de um valor maior, para evitar conflitos com os IDs já existentes no arquivo.
fila_pacientes = deque()
pilha_prontuarios = []
pacientes_internados = []

#A arvore funciona mais ou menos como uma estrutura de pastas.
#Porem, eu inicializo ela com um nó raiz, que é a "Clinica Geral", e todos os outros nós são subcategorias dela.
#No final, fica algo mais ou menos assim:
# Clinica Geral
#   - Especialidade (cardiologio por exemplo)
#       - Caso (Infarto por exemplo)
#   - Especialidade 2
#       - Caso 2
#       - Caso 3
#   .
#   .
#   .
arvore_clinica_geral = No("Clinica Geral")

id_lista = 99
id_fila = 204
id_pilha_num = 888

#Aqui, a função funciona assim:
#ela lê linha por linha do arquivo, e utiliza um split para separar os dados em posições de um array.
#Depois, ela verifica o tipo de dado que está sendo lido, e adiciona na lista, pilha, fila ou arvore correspondente, e repete o processo para os proximos dados.
def carregar_dados():
    print("Carregando dados...")
    global id_lista, id_fila, id_pilha_num
    if not os.path.exists(ARQUIVO):
        return
    with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if linha == "":
                continue
            partes = linha.split("|")
            tipo = partes[0]
            if tipo == "LISTA" and len(partes) == 5:
                print("Carregando listas...")
                pacientes_internados.append({"id": partes[1], "nome": partes[2], "leito": partes[3], "status": partes[4]})
                num = int(partes[1])
                if num > id_lista:
                    id_lista = num
            elif tipo == "FILA" and len(partes) == 4:
                print("Carregando filas...")
                fila_pacientes.append({"id": partes[1], "nome": partes[2], "prioridade": partes[3]})
                num = int(partes[1])
                if num > id_fila:
                    id_fila = num
            elif tipo == "PILHA" and len(partes) == 4:
                print("Carregando pilhas...")
                pilha_prontuarios.append({"id": partes[1], "paciente": partes[2], "procedimento": partes[3]})
                num = int(partes[1].split("-")[1])
                if num > id_pilha_num:
                    id_pilha_num = num
            elif tipo == "ARVORE" and (len(partes) == 3 or len(partes) == 4):
                especialidade_nome = partes[2]
                esp_no = pegar_no_filho(arvore_clinica_geral, especialidade_nome)
                if esp_no is None:
                    esp_no = No(especialidade_nome)
                    arvore_clinica_geral.subcategorias.append(esp_no)
                if len(partes) == 4:
                    caso_nome = partes[3]
                    caso_no = pegar_no_filho(esp_no, caso_nome)
                    if caso_no is None:
                        esp_no.subcategorias.append(No(caso_nome))


def mostrar_fila():
    if len(fila_pacientes) == 0:
        print("Fila vazia!")
        return
    pos = 1
    for paciente in fila_pacientes:
        print("Paciente: "+paciente["nome"]+" ----- ID: "+paciente["id"]+" ----- Prioridade: "+paciente["prioridade"]+" ----- Posicao: "+str(pos))
        pos+=1

#Para nao enrolar muito, eu vou explicar apenas uma função, pois as outras funções são bem parecidas, e funcionam da mesma forma.
# As funções de adicionar, adicionam o dado na lista, pilha ou fila correspondente, e incrementam o id correspondente.
# Mas novamente, sem mexer em nada do arquivo, pois o arquivo só é alterado quando o usuário escolhe a opção de salvar os dados.
# E se a função alterasse o arquivo, a função de salvar dados separadamente, cairia em desuso
def adicionar_paciente():
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        #O replace e o strip, sao utilizados para tratar oque o usuario digita, para evitar que ele digite o caracter "|" que é utilizado como separador no arquivo, e para remover espaços em branco no inicio e no final do input.
        nome = input("Digite o nome do paciente: ").replace("|", "").strip()
        prioridade = input("Digite a prioridade: ").replace("|", "").strip()
        if nome == "" or prioridade == "":
            print("Preencha todos os campos!")
        else:
            global id_fila
            id_fila += 1
            fila_pacientes.append({"id": str(id_fila), "nome": nome, "prioridade": prioridade})
            print("Paciente adicionado na fila com sucesso!")
    except Exception as e:
        print(f"Erro: {e}")
    print("Deseja adicionar outro paciente? SIM - NAO")
    resp = input().upper().strip()
    if resp == "SIM":
        adicionar_paciente()
    else:
        print("Voltando ao menu")

#Aqui, a função de remover paciente, remove o paciente do inicio da fila, e não do final, pois a fila funciona como uma fila de espera, onde o primeiro paciente a entrar na fila é o primeiro a ser atendido.
def remover_paciente():
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        if len(fila_pacientes) == 0:
            print("Fila vazia!")
        else:
            fila_pacientes.popleft()
            print("Paciente removido do inicio da fila com sucesso!")
    except Exception as e:
        print(f"Erro: {e}")
    print("Deseja remover outro paciente? SIM - NAO")
    resp = input().upper().strip()
    if resp == "SIM":
        remover_paciente()
    else:
        print("Voltando ao menu")

#Atualizar paciente, funciona da seguinte forma:
#Ele mostra a fila de pacientes, e pede para o usuário digitar o ID do paciente
#ele procura o paciente na fila, e se encontrar, ele pede para o usuário digitar o novo nome e a nova prioridade do paciente
def atualizar_paciente():
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        mostrar_fila()
        id_paciente = input("\nDigite o ID do paciente a ser atualizado: ").strip()
        encontrado = False
        for p in fila_pacientes:
            if p["id"] == id_paciente:
                encontrado = True
                paciente_novo = input("Digite o novo nome: ").replace("|", "").strip()
                nova_prioridade = input("Digite a nova prioridade: ").replace("|", "").strip()
                if paciente_novo == "" or nova_prioridade == "":
                    print("Preencha todos os campos!")
                    break
                p["nome"] = paciente_novo
                p["prioridade"] = nova_prioridade
                print("Paciente atualizado com sucesso!")
                break
        if not encontrado:
            print("Paciente não encontrado na fila!")
    except Exception as e:
        print(f"Erro: {e}")
    print("Deseja atualizar outro paciente? SIM - NAO")
    resp = input().upper().strip()
    if resp == "SIM":
        atualizar_paciente()
    else:
        print("Voltando ao menu")

#As funções de "mostrar", basicamente, apenas percorrem a lista, pilha ou fila correspondente, e imprimem os dados na tela.
def mostrar_prontuarios():
    if len(pilha_prontuarios) == 0:
        print("Pilha vazia!")
        return
    pos = 1
    for prontuario in reversed(pilha_prontuarios):
        topo = " <-- TOPO" if pos == 1 else ""
        print("Prontuario: "+prontuario["paciente"]+" ----- ID: "+prontuario["id"]+" ----- Procedimento: "+prontuario["procedimento"]+" ----- Posicao: "+str(pos)+topo)
        pos+=1

def adicionar_prontuario():
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        paciente = input("Digite o nome do paciente: ").replace("|", "").strip()
        procedimento = input("Digite o procedimento: ").replace("|", "").strip()
        if paciente == "" or procedimento == "":
            print("Preencha todos os campos!")
        else:
            global id_pilha_num
            id_pilha_num += 1
            id_str = "PRONT-"+str(id_pilha_num)
            pilha_prontuarios.append({"id": id_str, "paciente": paciente, "procedimento": procedimento})
            print("Prontuario adicionado com sucesso!")
    except Exception as e:
        print(f"Erro: {e}")
    print("Deseja adicionar outro prontuario? SIM - NAO")
    resp = input().upper().strip()
    if resp == "SIM":
        adicionar_prontuario()
    else:
        print("Voltando ao menu")

def remover_prontuario():
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        if len(pilha_prontuarios) == 0:
            print("Pilha vazia!")
        else:
            pilha_prontuarios.pop()
            print("Prontuario removido do topo com sucesso!")
    except Exception as e:
        print(f"Erro: {e}")
    print("Deseja remover outro prontuario? SIM - NAO")
    resp = input().upper().strip()
    if resp == "SIM":
        remover_prontuario()
    else:
        print("Voltando ao menu")

#A função de atualizar prontuario, funciona da seguinte forma:
#Ela mostra a pilha de prontuarios, e pede para o usuário digitar o ID do prontuario
#ele procura o prontuario na pilha, e se encontrar, ele pede para o usuário digitar o novo nome do paciente e o novo procedimento do prontuario
def atualizar_prontuario():
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        mostrar_prontuarios()
        id_antigo = input("\nDigite o ID do prontuario a ser atualizado: ").upper().strip()
        encontrado = False
        for p in pilha_prontuarios:
            if p["id"] == id_antigo:
                encontrado = True
                paciente_novo = input("Digite o novo nome do paciente: ").replace("|", "").strip()
                procedimento_novo = input("Digite o novo procedimento: ").replace("|", "").strip()
                if paciente_novo == "" or procedimento_novo == "":
                    print("Preencha todos os campos!")
                    break
                p["paciente"] = paciente_novo
                p["procedimento"] = procedimento_novo
                print("Prontuario atualizado com sucesso!")
                break
        if not encontrado:
            print("Prontuario não encontrado!")
    except Exception as e:
        print(f"Erro: {e}")
    print("Deseja atualizar outro prontuario? SIM - NAO")
    resp = input().upper().strip()
    if resp == "SIM":
        atualizar_prontuario()
    else:
        print("Voltando ao menu")

def mostrar_pacientes():
    if len(pacientes_internados) == 0:
        print("Nenhum paciente internado!")
        return
    pos = 1
    for paciente in pacientes_internados:
        print("Paciente: "+paciente["nome"]+" ----- ID: "+paciente["id"]+" ----- Leito: "+paciente["leito"]+" ----- Status: "+paciente["status"]+" ----- Posicao: "+str(pos))
        pos+=1

def cadastrar_paciente():
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        nome = input("Digite o nome do paciente: ").replace("|", "").strip()
        leito = input("Digite o leito: ").replace("|", "").strip()
        status = input("Digite o status (Estavel ou Observacao): ").replace("|", "").strip()
        if nome == "" or leito == "" or status == "":
            print("Preencha todos os campos!")
        else:
            #Aqui, eu utilizo a palavra chave "global" para poder alterar a variável id_lista que está fora da função, pois se eu não utilizar o global, a variável id_lista dentro da função seria uma variável local, e não alteraria a variável id_lista que está fora da função.
            #Lembra um pouco o this do Java, que é utilizado para referenciar a variável da classe, e não a variável local do método.
            global id_lista
            id_lista += 1
            pacientes_internados.append({"id": str(id_lista), "nome": nome, "leito": leito, "status": status})
            print("Paciente cadastrado com sucesso!")
    except Exception as e:
        print(f"Erro: {e}")
    print("Deseja cadastrar outro paciente? SIM - NAO")
    #Aqui, eu utilizo o upper() para transformar a resposta do usuário em maiúscula, e o strip() para remover espaços em branco no inicio e no final da resposta, para evitar que o usuário digite " sim " ou "Sim" e o sistema não reconheça como uma resposta válida.
    resp = input().upper().strip()
    if resp == "SIM":
        cadastrar_paciente()
    else:
        input("\nPressione ENTER para continuar...")

def remover_paciente_lista():
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        mostrar_pacientes()
        id_paciente = input("\nDigite o ID do paciente a ser removido: ").strip()
        encontrado = False
        for p in pacientes_internados:
            if p["id"] == id_paciente:
                pacientes_internados.remove(p)
                print("Paciente removido com sucesso!")
                encontrado = True
                break
        if not encontrado:
            print("Paciente não encontrado!")
    except Exception as e:
        print(f"Erro: {e}")
    print("Deseja remover outro paciente? SIM - NAO")
    resp = input().upper().strip()
    if resp == "SIM":
        remover_paciente_lista()
    else:
        input("\nPressione ENTER para continuar...")

def atualizar_paciente_lista():
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        mostrar_pacientes()
        id_paciente = input("\nDigite o ID do paciente a ser atualizado: ").strip()
        encontrado = False
        for p in pacientes_internados:
            if p["id"] == id_paciente:
                encontrado = True
                novo_nome = input("Digite o novo nome: ").replace("|", "").strip()
                novo_leito = input("Digite o novo leito: ").replace("|", "").strip()
                novo_status = input("Digite o novo status (Estavel ou Observacao): ").replace("|", "").strip()
                if novo_nome == "" or novo_leito == "" or novo_status == "":
                    print("Preencha todos os campos!")
                    break
                p["nome"] = novo_nome
                p["leito"] = novo_leito
                p["status"] = novo_status
                print("Paciente atualizado com sucesso!")
                break
        if not encontrado:
            print("Paciente não encontrado!")
    except Exception as e:
        print(f"Erro: {e}")
    print("Deseja atualizar outro paciente? SIM - NAO")
    resp = input().upper().strip()
    if resp == "SIM":
        atualizar_paciente_lista()
    else:
        input("\nPressione ENTER para continuar...")

def mostrar_especialidades():
    os.system('cls' if os.name == 'nt' else 'clear')
    if len(arvore_clinica_geral.subcategorias) == 0:
        print("Nenhum dado na arvore!")
        return
    print(arvore_clinica_geral.nome)
    for sub in arvore_clinica_geral.subcategorias:
        print("----" + sub.nome)
        for ins in sub.subcategorias:
            print("     -" + ins.nome)

#Essa função é utilizada para verificar se uma especialidade ou caso já existe na árvore, para evitar duplicatas, ou entao,
# para não acabar tentando atualizar ou remover uma especialidade ou caso que não existe na árvore.
def verificar_existencia_especialidade(no, valor):
    if no is None:
        return False
    if no.nome.lower() == valor.lower():
        return True
    for sub in no.subcategorias:
        if verificar_existencia_especialidade(sub, valor):
            return True
    return False

def cadastrar_especialidade():
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        nome = input("Digite o nome da especialidade (subcategoria): ").replace("|", "").strip()
        if not nome:
            print("O nome nao pode ser vazio!")
            return

        if verificar_existencia_especialidade(arvore_clinica_geral, nome):
            print("A especialidade ja existe!")
            return
        else:
            sub = No(nome)
            arvore_clinica_geral.subcategorias.append(sub)
            print("Especialidade cadastrada com sucesso!")
    except Exception as e:
        print(f"Erro: {e}")

def cadastrar_tipo_caso():
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        esp = input("Digite o nome da especialidade onde o caso sera inserido:\n").strip()

        if not esp:
            print("A especialidade nao pode estar vazia!")
            return
        # Aqui, eu verifico se a especialidade existe na árvore, e caso exista, eu pego o nó da especialidade, e adiciono o caso como um nó filho da especialidade.
        if verificar_existencia_especialidade(arvore_clinica_geral, esp):
            no = pegar_no_filho(arvore_clinica_geral, esp)
            if no is None or no == arvore_clinica_geral:
                print("Essa especialidade nao existe!")
                return

            caso = input("Digite o tipo de caso:\n").replace("|", "").strip()
            if not caso:
                print("O caso nao pode estar vazio!")
                return

            if verificar_existencia_especialidade(no, caso):
                print("Esse caso ja existe!")
                return

            no.subcategorias.append(No(caso))
            print("Caso adicionado com sucesso!")
        else:
            print("Essa especialidade nao existe!")
    except Exception as e:
        print(f"Erro: {e}")

def atualizar_especialidade():
    #Esses os.system são utilizados para limpar o terminal, para ficar mais bonito.
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        esp = input("Digite o nome da especialidade: \n").strip()
        if not esp:
            print("A especialidade nao pode estar vazia!")
            return
        if esp.lower() == arvore_clinica_geral.nome.lower():
            print("Nao e possivel alterar a " + arvore_clinica_geral.nome + "!")
            return
        if verificar_existencia_especialidade(arvore_clinica_geral,esp):
            esp_antiga = pegar_no_filho(arvore_clinica_geral, esp)
            if esp_antiga is None:
                print("Essa especialidade nao existe!")
                return
            novo_nome = input("Digite o novo nome: \n").replace("|", "").strip()
            if not novo_nome:
                print("O novo nome nao pode estar vazio!")
                return
            esp_antiga.nome = novo_nome
            print("Especialidade atualizada com sucesso!")
        else:
            print("Essa especialidade nao existe!")
            return
    except Exception as e:
        print(f"Erro: {e}")
       
def atualizar_caso():
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        esp = input("Digite o nome da especialidade: \n").strip()
        if not esp:
            print("A especialidade nao pode estar vazia!")
            return
        if verificar_existencia_especialidade(arvore_clinica_geral,esp):
            caso_antigo_nome = input("Digite o nome do caso a ser alterado: \n").strip()
            if not caso_antigo_nome:
                print("O caso nao pode estar vazio!")
                return
            #Aqui é um exemplo do que eu falei la em cima sobre essa função
            #Eu pego a especialidade passando o nó pai dela, e logo em baixo, eu pego um caso (Nó dele)
            #com base na especialidade que eu peguei, que é o nó pai do caso.
            especialidade_pai = pegar_no_filho(arvore_clinica_geral, esp)
            if verificar_existencia_especialidade(especialidade_pai, caso_antigo_nome):
                caso_antigo = pegar_no_filho(especialidade_pai, caso_antigo_nome)
                if caso_antigo is None or caso_antigo == especialidade_pai:
                    print("Este caso nao existe!")
                    return

                novo_nome = input("Digite o novo nome: \n").replace("|", "").strip()
                if not novo_nome:
                    print("O novo nome nao pode estar vazio!")
                    return
                if verificar_existencia_especialidade(especialidade_pai, novo_nome):
                    print("Este caso ja existe!")
                    return
                caso_antigo.nome = novo_nome
                print("Caso atualizado com sucesso!")
            else:
                print("Este caso nao existe!")
                return
        else:
            print("Essa especialidade nao existe!")
            return
    except Exception as e:
        print(f"Erro: {e}") 

def remover_especialidade():
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        esp = input("Digite o nome da especialidade: \n").strip()
        if not esp:
            print("A especialidade nao pode estar vazia!")
            return
        especialidade_antiga_no = pegar_no_filho(arvore_clinica_geral, esp)
        
        if especialidade_antiga_no is None or especialidade_antiga_no == arvore_clinica_geral:
            print("Essa especialidade nao existe!")
            return
        
        resp = input("Tem certeza que deseja remover a especialidade? Isso removera todos os casos junto. S - N: ").upper().strip()
        if resp not in ["S", "N"]:
            print("Voce deve digitar S ou N!")
            return
        if resp == "N":
            print("Operacao cancelada!")
            return
        print("Apagando casos...")
        especialidade_antiga_no.subcategorias.clear()
        print("Removendo especialidade...")
        arvore_clinica_geral.subcategorias.remove(especialidade_antiga_no)
        print("Especialidade removida com sucesso!")
        
    except Exception as e:
        print(f"Erro: {e}")

def remover_caso():
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        esp = input("Digite o nome da especialidade:\n").strip()
        if not esp:
            print("A especialidade nao pode estar vazia!")
            return
        esp_no = pegar_no_filho(arvore_clinica_geral, esp)
        if esp_no is None or esp_no == arvore_clinica_geral:
            print("Essa especialidade nao existe!")
            return
        caso = input("Digite o nome do caso a ser removido:\n").strip()
        if not caso:
            print("O nome do caso nao pode estar vazio!")
            return
        caso_no = pegar_no_filho(esp_no, caso)
        if caso_no is None or caso_no == esp_no:
            print("Esse caso nao existe!")
            return
        resp = input("Voce realmente deseja remover este caso? S - N: ").upper().strip()
        if resp not in ["S", "N"]:
            print("Voce deve digitar S ou N!")
            return
        if resp == "N":
            print("Operacao cancelada!")
            return
        print("Removendo caso...")
        esp_no.subcategorias.remove(caso_no)
        print("Caso removido com sucesso!")
    except Exception as e:
        print(f"Erro: {e}")

#Aqui, eu criei um loop infinito, que mostra o menu principal do sistema, e espera o usuário digitar uma opção.
#Dependendo da opção digitada, ele entra em um "submenu" correspondente, que mostra as opções de cada estrutura de dados, e espera o usuário digitar uma opção.
while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("======================")
    print("(1) - Controle de Atendimentos")
    print("(2) - Controle de Prontuarios")
    print("(3) - Controle de Pacientes")
    print("(4) - Controle de Especialidades")
    print("(5) - Salvar Dados")
    print("(6) - Carregar Dados")
    print("(7) - Sair")
    print("======================")

    try:
        r = int(input("Digite uma opção: "))

        if r == 1:
            while True:
                os.system('cls' if os.name == 'nt' else 'clear')
                print("===============Controle de Atendimentos=================")
                print("(1) - Inserir paciente na fila")
                print("(2) - Remover paciente da fila")
                print("(3) - Atualizar paciente da fila")
                print("(4) - Consultar fila de pacientes")
                print("(5) - Voltar")
                print("================================")

                try:
                    op = int(input("Digite uma opção: "))

                    if op == 5:
                        break
                    elif op == 1:
                        adicionar_paciente()
                    elif op == 2:
                        remover_paciente()
                    elif op == 3:
                        atualizar_paciente()
                    elif op == 4:
                        os.system('cls' if os.name == 'nt' else 'clear')
                        mostrar_fila()
                        input("\nPressione ENTER para continuar...")
                    else:
                        print("Digite uma opção válida!")
                        input("\nPressione ENTER para continuar...")

                except ValueError:
                    print("Digite apenas números!")
                    input("\nPressione ENTER para continuar...")

        elif r == 2:
            while True:
                os.system('cls' if os.name == 'nt' else 'clear')
                print("===============Controle de Prontuarios=================")
                print("(1) - Inserir prontuario")
                print("(2) - Remover prontuario")
                print("(3) - Atualizar prontuario")
                print("(4) - Consultar prontuarios")
                print("(5) - Voltar")
                print("================================")

                try:
                    op = int(input("Digite uma opção: "))

                    if op == 5:
                        break
                    elif op == 1:
                        adicionar_prontuario()
                    elif op == 2:
                        remover_prontuario()
                    elif op == 3:
                        atualizar_prontuario()
                    elif op == 4:
                        os.system('cls' if os.name == 'nt' else 'clear')
                        mostrar_prontuarios()
                        input("\nPressione ENTER para continuar...")
                    else:
                        print("Digite uma opção válida!")
                        input("\nPressione ENTER para continuar...")

                except ValueError:
                    print("Digite apenas números!")
                    input("\nPressione ENTER para continuar...")

        elif r == 3:
            while True:
                os.system('cls' if os.name == 'nt' else 'clear')
                print("===============Controle de Pacientes=================")
                print("(1) - Cadastrar Paciente")
                print("(2) - Remover Paciente")
                print("(3) - Atualizar Paciente")
                print("(4) - Consultar Pacientes")
                print("(5) - Voltar")
                print("================================")

                try:
                    op = int(input("Digite uma opção: "))

                    if op == 5:
                        break
                    elif op == 1:
                        cadastrar_paciente()
                    elif op == 2:
                        remover_paciente_lista()
                    elif op == 3:
                        atualizar_paciente_lista()
                    elif op == 4:
                        os.system('cls' if os.name == 'nt' else 'clear')
                        mostrar_pacientes()
                        input("\nPressione ENTER para continuar...")
                    else:
                        print("Digite uma opção válida!")
                        input("\nPressione ENTER para continuar...")

                except ValueError:
                    print("Digite apenas números!")
                    input("\nPressione ENTER para continuar...")

        elif r == 4:
            while True:
                os.system('cls' if os.name == 'nt' else 'clear')
                print("===============Controle de Especialidades=================")
                print("(1) - Cadastrar Especialidade")
                print("(2) - Remover Especialidade")
                print("(3) - Atualizar Especialidade")
                print("(4) - Consultar Especialidades")
                print("(5) - Cadastrar Caso")
                print("(6) - Remover Caso")
                print("(7) - Atualizar Caso")
                print("(8) - Voltar")
                print("================================")

                try:
                    op = int(input("Digite uma opção: "))

                    if op == 8:
                        break
                    elif op == 1:
                        cadastrar_especialidade()
                    elif op == 2:
                        remover_especialidade()
                    elif op == 3:
                        atualizar_especialidade()
                    elif op == 4:
                        mostrar_especialidades()
                    elif op == 5:
                        cadastrar_tipo_caso()
                    elif op == 6:
                        remover_caso()
                    elif op == 7:
                        atualizar_caso()
                    else:
                        print("Digite uma opção válida!")
                    input("\nPressione ENTER para continuar...")
                except ValueError:
                    print("Digite apenas números!")
                    input("\nPressione ENTER para continuar...")

        elif r == 5:
            salvar_dados()
            print("Dados salvos com sucesso em " + ARQUIVO + "!")
            input("\nPressione ENTER para continuar...")

        elif r == 6:
            os.system('cls' if os.name == 'nt' else 'clear')
            if checar_file():
                print("Carregando dados...")
                carregar_dados()
                print("Dados carregados com sucesso!")
                input("\nPressione ENTER para continuar...")
            else:
                print("O arquivo nao existe!")
                input("\nPressione ENTER para continuar...")
        elif r == 7:
            resp = input("Deseja salvar os dados antes de sair? S - N: ").upper().strip()
            if resp == "S":
                salvar_dados()
                print("Dados salvos com sucesso em " + ARQUIVO + "!")
            print("Encerrando o programa...")
            break

        else:
            print("Digite uma opção válida!")
            input("\nPressione ENTER para continuar...")

    except ValueError:
        print("Digite apenas números!")
        input("\nPressione ENTER para continuar...")