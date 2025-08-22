print ("""
███████╗░█████╗░██████╗░███╗░░░███╗  ████████╗███████╗░█████╗░██╗░░██╗
██╔════╝██╔══██╗██╔══██╗████╗░████║  ╚══██╔══╝██╔════╝██╔══██╗██║░░██║
█████╗░░███████║██████╔╝██╔████╔██║  ░░░██║░░░█████╗░░██║░░╚═╝███████║
██╔══╝░░██╔══██║██╔══██╗██║╚██╔╝██║  ░░░██║░░░██╔══╝░░██║░░██╗██╔══██║
██║░░░░░██║░░██║██║░░██║██║░╚═╝░██║  ░░░██║░░░███████╗╚█████╔╝██║░░██║
╚═╝░░░░░╚═╝░░╚═╝╚═╝░░╚═╝╚═╝░░░░░╚═╝  ░░░╚═╝░░░╚══════╝░╚════╝░╚═╝░░╚═╝

░██████╗░█████╗░██╗░░░░░██╗░░░██╗████████╗██╗░█████╗░███╗░░██╗░██████╗
██╔════╝██╔══██╗██║░░░░░██║░░░██║╚══██╔══╝██║██╔══██╗████╗░██║██╔════╝
╚█████╗░██║░░██║██║░░░░░██║░░░██║░░░██║░░░██║██║░░██║██╔██╗██║╚█████╗░
░╚═══██╗██║░░██║██║░░░░░██║░░░██║░░░██║░░░██║██║░░██║██║╚████║░╚═══██╗
██████╔╝╚█████╔╝███████╗╚██████╔╝░░░██║░░░██║╚█████╔╝██║░╚███║██████╔╝
╚═════╝░░╚════╝░╚══════╝░╚═════╝░░░░╚═╝░░░╚═╝░╚════╝░╚═╝░░╚══╝╚═════╝░""")

import math
import pandas as pd  # Importando pandas para manipulação de dados e salvamento em CSV

# Função para validar entradas numéricas
def obter_numero_valido(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Entrada inválida! Por favor, insira um número válido.")

# Função para calcular a área e o insumo necessário
def calcular_area(cultura, dados_cultura):
    print(f"\n--- Coletando dados para {cultura} ---")
    
    # Pergunta sobre a forma geométrica
    while True:
        forma = input("Qual é a forma geométrica do terreno (quadrado, retângulo, triângulo ou trapézio)? ").lower()
        if forma in ['quadrado', 'retângulo', 'triângulo', 'trapézio']:
            break
        else:
            print("Opção inválida! Escolha entre 'quadrado', 'retângulo', 'triângulo' ou 'trapézio'.")
    
    # Pergunta sobre o tamanho do terreno
    while True:
        unidade = input("Você quer informar o tamanho do terreno em hectares ou metros quadrados? (Digite 'hectares' ou 'm²'): ").lower()
        if unidade in ['hectares', 'm²']:
            break
        else:
            print("Unidade inválida! Digite 'hectares' ou 'm²'.")
    
    if unidade == 'hectares':
        area_m2 = obter_numero_valido(f"Qual é o tamanho do terreno para o {cultura} em hectares? ") * 10000  # Conversão para metros quadrados
    elif unidade == 'm²':
        area_m2 = obter_numero_valido(f"Qual é o tamanho do terreno para o {cultura} em metros quadrados? ")

    # Dedução das dimensões com base na área fornecida
    if forma == 'quadrado':
        if area_m2 <= 0:
            print("A área fornecida deve ser um valor positivo.")
            return
        lado = math.sqrt(area_m2)  # Lado do quadrado
        print(f"A área do quadrado corresponde a um lado de {lado:.2f} metros.")
        comprimento = largura = lado
    
    elif forma == 'retângulo':
        comprimento = 10  # Definimos um valor fixo para o comprimento
        if comprimento <= 0:
            print("O comprimento deve ser um valor positivo.")
            return
        largura = area_m2 / comprimento  # Largura é calculada a partir da área e do comprimento informado
        print(f"A largura do retângulo foi calculada como {largura:.2f} metros.")
    
    elif forma == 'triângulo':  # Aqui está a alteração
        base = 10  # Definimos um valor fixo para a base
        if base <= 0:
            print("A base deve ser um valor positivo.")
            return
        altura = (2 * area_m2) / base  # A altura é calculada com base na fórmula da área do triângulo
        print(f"A altura do triângulo foi calculada como {altura:.2f} metros.")
    
    elif forma == 'trapézio':
        base1 = 10  # Definimos um valor fixo para a base maior
        if base1 <= 0:
            print("A base maior deve ser um valor positivo.")
            return
        altura = area_m2 / base1  # Calculando altura de acordo com a fórmula da área do trapézio
        base2 = base1  # Calculando base menor igual à base maior para simplificação
        print(f"A base menor do trapézio foi calculada como {base2:.2f} metros e a altura foi calculada como {altura:.2f} metros.")
    
    # Pergunta sobre o insumo
    insumos = ['fosfato', 'nitrogênio', 'calcário', 'potássio']
    print(f"Escolha o insumo para o {cultura}:")
    for i, insumo in enumerate(insumos, 1):
        print(f"{i}. {insumo}")
    escolha_insumo = int(input("Digite o número correspondente ao insumo desejado: "))
    insumo_escolhido = insumos[escolha_insumo - 1]
    
    # Pergunta sobre a quantidade de insumo por metro quadrado e a unidade
    while True:
        unidade_insumo = input("Você deseja informar a quantidade de insumo em mililitros (mL) ou litros (L)? (Digite 'mL' ou 'L'): ").lower()
        if unidade_insumo in ['l', 'ml']:
            break
        else:
            print("Unidade inválida! Digite 'L' para litros ou 'mL' para mililitros.")
    
    if unidade_insumo == 'l':
        quantidade_insumo = obter_numero_valido(f"Qual a quantidade de {insumo_escolhido} por metro quadrado (em L)? ") * 1000  # Conversão para mL
    elif unidade_insumo == 'ml':
        quantidade_insumo = obter_numero_valido(f"Qual a quantidade de {insumo_escolhido} por metro quadrado (em mL)? ")
    
    # Cálculo do insumo necessário
    quantidade_total_insumo = quantidade_insumo * area_m2  # mL
    quantidade_total_litros = quantidade_total_insumo / 1000  # Litros
    
    # Conversão para hectares
    area_hectares = area_m2 / 10000  # 1 hectare = 10.000 m²

    # Armazenar os dados no vetor
    dados_cultura.append({
        'cultura': cultura,
        'area_m2': area_m2,
        'area_hectares': area_hectares,
        'insumo': insumo_escolhido,
        'quantidade_insumo': quantidade_total_litros,
        'quantidade_insumo_ml': quantidade_total_insumo
    })
    
    # Salvar os dados no arquivo CSV
    df = pd.DataFrame(dados_cultura)  # Converter os dados para um DataFrame
    df.to_csv('dados_cultura.csv', index=False)  # Salvar em CSV
    print("Dados salvos no arquivo 'dados_cultura.csv'")

# Função para exibir os dados coletados
def exibir_dados(dados_cultura):
    if len(dados_cultura) == 0:
        print("Nenhum dado registrado!")
    else:
        for i, dado in enumerate(dados_cultura, 1):
            print(f"\n--- Dados para a {dado['cultura']} #{i} ---")
            print(f"Área de plantio: {dado['area_m2']} m² ({dado['area_hectares']:.2f} hectares)")
            print(f"Insumo escolhido: {dado['insumo']}")
            print(f"Quantidade total de insumo necessária: {dado['quantidade_insumo']:.2f} litros ({dado['quantidade_insumo_ml']} mL)")

# Função para atualizar os dados
def atualizar_dados(dados_cultura):
    exibir_dados(dados_cultura)
    while True:
        try:
            index = int(input("Digite o número do dado que você deseja atualizar: ")) - 1
            if 0 <= index < len(dados_cultura):
                cultura = dados_cultura[index]['cultura']
                print(f"\n--- Atualizando dados para {cultura} ---")
                calcular_area(cultura, dados_cultura)
                break
            else:
                print("Índice inválido! Tente novamente.")
        except ValueError:
            print("Por favor, digite um número válido.")

# Função para deletar os dados
def deletar_dados(dados_cultura):
    exibir_dados(dados_cultura)
    while True:
        try:
            index = int(input("Digite o número do dado que você deseja deletar: ")) - 1
            if 0 <= index < len(dados_cultura):
                del dados_cultura[index]
                print("Dado deletado com sucesso!")
                break
            else:
                print("Índice inválido! Tente novamente.")
        except ValueError:
            print("Por favor, digite um número válido.")

# Função principal com o menu
def menu():
    dados_cultura = []  # Vetor onde os dados serão armazenados
    while True:
        print("\n--- Menu ---")
        print("1. Entrada de dados")
        print("2. Saída de dados")
        print("3. Atualização de dados")
        print("4. Deleção de dados")
        print("5. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            # Coletando dados para Café
            calcular_area("Café", dados_cultura)
            # Coletando dados para Milho
            calcular_area("Milho", dados_cultura)
        elif opcao == '2':
            exibir_dados(dados_cultura)
        elif opcao == '3':
            atualizar_dados(dados_cultura)
        elif opcao == '4':
            deletar_dados(dados_cultura)
        elif opcao == '5':
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida! Tente novamente.")

# Rodar o menu principal
menu()
