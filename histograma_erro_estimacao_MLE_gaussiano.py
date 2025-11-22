# Universidade do Estado do Rio de Janeiro - UERJ.
# Instituto Politécnico - IPRJ.
# Programa de Pós-graduação em Modelagem Computacional - PPGMC - Doutorado.
# EXPERIMENTO ATLAS - Reconstrução de sinal pelo método baseado no Estimador de Máxima Verossimilhança (Maximum Likelihood Estimator - MLE) gaussiano.
# Autor: Guilherme Barroso Morett.
# Data: 22 de novembro de 2025.

# Objetivo do código: plote do histograma do erro de estimação da amplitude pelo método baseado no Estimador de Máxima Verossimilhança (Maximum Likelihood Estimator - MLE) gaussiano.

"""

Organização do Código:

Instruções presentes:

1) Instrução para o plote do histograma do tipo A do erro de estimação da amplitude pelo método MLE gaussiano.
Entrada: número de ocupação, vetor do erro de estimação da amplitude, média, variância e desvio padrão do erro de estimação da amplitude.
Saída: nada.

2) Instrução para o plote do histograma do tipo B do erro de estimação da amplitude pelo método MLE gaussiano.
Entrada: número de ocupação, vetores do erro de estimação da amplitude, médias, variâncias e desvios padrão do erro de estimação da amplitude para os janelamentos 7, 15 e 19.
Saída: nada.

3) Função para o cálculo dos dados estatísticos do erro de estimação pelo método MLE gaussiano.
Entrada: número de janelamento, número de amostras, vetor de pulsos de sinais, vetor da amplitude de referência e vetor de ruídos.
Saída: vetor do erro de estimação, média, variância e desvio padrão associados.

4) Instrução principal.
Entrada: nada.
Saída: nada.

"""

# Importação das bibliotecas.
import numpy as np
import matplotlib.pyplot as plt
import random as rd
import os
from termcolor import colored

# Importação dos arquivos.
from leitura_dados_OC_MLE_gaussiano import *
from leitura_dados_ruidos_MLE_gaussiano import *
from funcao_pulso_referencia_e_derivada_MLE_gaussiano import *
from metodo_MLE_gaussiano import *
from calculo_erro_estimacao_MLE_gaussiano import *

# Impressão de uma linha que representa o início do programa.
print("\n----------------------------------------------------------------------------------------------------------------------\n")

# Título do programa.

# A variável titulo_programa armazena o título em negrito.
titulo_programa = colored("Análise do erro de estimação da amplitude pelo método de Máxima Verossimilhança (MLE) Gaussiano:\n", attrs=["bold"])

# Impressão do título do programa.
print(titulo_programa)

### --- 1) INSTRUÇÃO PARA A CONSTRUÇÃO DO HISTOGRAMA DO TIPO A DO ERRO DE ESTIMAÇÃO DA AMPLITUDE PELO MÉTODO MLE GAUSSIANO ---- ###

# Definição de instrução para o plot do histograma do tipo A do erro de estimação da amplitude pelo método MLE gaussiano.
def instrucao_histograma_A_erro_estimacao_amplitude_MLE_gaussiano(numero_ocupacao, vetor_erro_estimacao_amplitude, media_erro_estimacao_amplitude, var_erro_estimacao_amplitude, desvio_padrao_erro_estimacao_amplitude):
    
    # Nomeação do eixo x de acordo com a amplitude.
    plt.xlabel('Erro de estimação da amplitude (ADC Count)', fontsize = 18)
        
    # Definição do tamanho dos números do eixo x.    
    plt.xticks(fontsize = 16)

    # Nomeação do eixo y.
    plt.ylabel('Número de eventos', fontsize = 18)
    
    # Definição do tamanho dos números do eixo y.
    plt.yticks(fontsize = 16)
    
    # Impressão do título do gráfico (recomendável para a apresentação de slides).
    plt.title(f"Ocupação {numero_ocupacao}", fontsize = 18)
    
    # A variável n_bins recebe a quantidade de bins presente no histograma.
    n_bins = 100
    
    # A variável x_inf recebe o valor inferior do eixo das abscissas.
    x_inf = -300
    
    # A variável x_sup recebe o valor superior do eixo das abscissas.
    x_sup = 300
    
    # Conversão das variáveis para strings adaptadas para o sistema numérico brasileiro.

    media_erro_estimacao_amplitude = round(media_erro_estimacao_amplitude, 6)
    media_erro_estimacao_amplitude = str(media_erro_estimacao_amplitude).replace('.', ',')
    
    var_erro_estimacao_amplitude = round(var_erro_estimacao_amplitude, 6)
    var_erro_estimacao_amplitude = str(var_erro_estimacao_amplitude).replace('.', ',')
    
    desvio_padrao_erro_estimacao_amplitude = round(desvio_padrao_erro_estimacao_amplitude, 6)
    desvio_padrao_erro_estimacao_amplitude = str(desvio_padrao_erro_estimacao_amplitude).replace('.', ',')

    # A variável texto recebe uma string com as informações de interesse.
    texto = f"Média: {media_erro_estimacao_amplitude} \n Variância: {var_erro_estimacao_amplitude} \n Desvio padrão: {desvio_padrao_erro_estimacao_amplitude}"

    # Definição do histograma a partir do vetor vetor_erro_amplitude.
    plt.hist(vetor_erro_estimacao_amplitude, bins = n_bins, range = [x_inf, x_sup], edgecolor = 'black', linewidth = 1.2)
    
    # Posicionamento do texto no gráfico.
    plt.text(0.99, 0.98, texto, horizontalalignment = 'right',
    verticalalignment = 'top',
    transform = plt.gca().transAxes,
    bbox = dict(facecolor = 'white', alpha = 0.5),
    fontsize = 14)

    # Criação de grid.
    plt.grid()

    # Exibição do gráfico.
    plt.show()

### --------------------------------------------------------------------------------------------------------------------------- ###

### --- 3) INSTRUÇÃO PARA A CONSTRUÇÃO DO HISTOGRAMA DO TIPO B DO ERRO DE ESTIMAÇÃO DA AMPLITUDE PELO MÉTODO MLE GAUSSIANO ---- ###

# Definição de instrução para o plot dos histogramas do tipo B do erro de estimação da amplitude para diferentes janelamentos para uma dada ocupação pelo método MLE gaussiano.
def instrucao_histograma_B_erro_estimacao_amplitude_MLE_gaussiano(n_ocupacao, vetor_erro_estimacao_amplitude_J7, media_erro_estimacao_amplitude_J7, var_erro_estimacao_amplitude_J7, desvio_padrao_erro_estimacao_amplitude_J7, vetor_erro_estimacao_amplitude_J15, media_erro_estimacao_amplitude_J15, var_erro_estimacao_amplitude_J15, desvio_padrao_erro_estimacao_amplitude_J15, vetor_erro_estimacao_amplitude_J19, media_erro_estimacao_amplitude_J19, var_erro_estimacao_amplitude_J19, desvio_padrao_erro_estimacao_amplitude_J19):
    
    # Nomeação do eixo x de acordo com o termo da amplitude.
    plt.xlabel("Erro de estimação da amplitude (ADC Count)", fontsize = 18)
        
    # Definição do tamanho dos números do eixo x.    
    plt.xticks(fontsize = 16)

    # Nomeação do eixo y.
    plt.ylabel('Número de eventos', fontsize = 18)
    
    # Definição do tamanho dos números do eixo y.
    plt.yticks(fontsize = 16)
    
    # A variável n_bins recebe a quantidade de bins presente no histograma.
    n_bins = 100
    
    # A variável x_inf recebe o valor inferior do eixo das abscissas.
    x_inf = -300
    
    # A variável x_sup recebe o valor superior do eixo das abscissas.
    x_sup = 300
    
    # Conversão das variáveis para strings adaptadas para o sistema numérico brasileiro.
    
    media_erro_estimacao_amplitude_J7 = round(media_erro_estimacao_amplitude_J7, 6)
    media_erro_estimacao_amplitude_J7 = str(media_erro_estimacao_amplitude_J7).replace('.', ',')
    
    var_erro_estimacao_amplitude_J7 = round(var_erro_estimacao_amplitude_J7, 6)
    var_erro_estimacao_amplitude_J7 = str(var_erro_estimacao_amplitude_J7).replace('.', ',')
    
    desvio_padrao_erro_estimacao_amplitude_J7 = round(desvio_padrao_erro_estimacao_amplitude_J7, 6)
    desvio_padrao_erro_estimacao_amplitude_J7 = str(desvio_padrao_erro_estimacao_amplitude_J7).replace('.', ',')
    
    media_erro_estimacao_amplitude_J15 = round(media_erro_estimacao_amplitude_J15, 6)
    media_erro_estimacao_amplitude_J15 = str(media_erro_estimacao_amplitude_J15).replace('.', ',')
    
    var_erro_estimacao_amplitude_J15 = round(var_erro_estimacao_amplitude_J15, 6)
    var_erro_estimacao_amplitude_J15 = str(var_erro_estimacao_amplitude_J15).replace('.', ',')
    
    desvio_padrao_erro_estimacao_amplitude_J15 = round(desvio_padrao_erro_estimacao_amplitude_J15, 6)
    desvio_padrao_erro_estimacao_amplitude_J15 = str(desvio_padrao_erro_estimacao_amplitude_J15).replace('.', ',')
    
    media_erro_estimacao_amplitude_J19 = round(media_erro_estimacao_amplitude_J19, 6)
    media_erro_estimacao_amplitude_J19 = str(media_erro_estimacao_amplitude_J19).replace('.', ',')
    
    var_erro_estimacao_amplitude_J19 = round(var_erro_estimacao_amplitude_J19, 6)
    var_erro_estimacao_amplitude_J19 = str(var_erro_estimacao_amplitude_J19).replace('.', ',')
    
    desvio_padrao_erro_estimacao_amplitude_J19 = round(desvio_padrao_erro_estimacao_amplitude_J19, 6)
    desvio_padrao_erro_estimacao_amplitude_J19 = str(desvio_padrao_erro_estimacao_amplitude_J19).replace('.', ',')
    
    # A variável legenda_J7 recebe a legenda do histograma para o janelamento 7.
    legenda_J7 = f'Janelamento 7\nMédia: {media_erro_estimacao_amplitude_J7}\nVariância: {var_erro_estimacao_amplitude_J7}\nDesvio Padrão: {desvio_padrao_erro_estimacao_amplitude_J7}'
    
    # A variável legenda_J15 recebe a legenda do histograma para o janelamento 15.
    legenda_J15 = f'Janelamento 15\nMédia: {media_erro_estimacao_amplitude_J15}\nVariância: {var_erro_estimacao_amplitude_J15}\nDesvio Padrão: {desvio_padrao_erro_estimacao_amplitude_J15}'
    
    # A variável legenda_J19 recebe a legenda do histograma para o janelamento 19.
    legenda_J19 = f'Janelamento 19\nMédia: {media_erro_estimacao_amplitude_J19}\nVariância: {var_erro_estimacao_amplitude_J19}\nDesvio Padrão: {desvio_padrao_erro_estimacao_amplitude_J19}'
    
    # Definição dos histogramas para diferentes janelamentos e uma dada ocupação.
    plt.hist(vetor_erro_estimacao_amplitude_J7, bins = n_bins, color='blue', range = [x_inf, x_sup], histtype = 'step', label = legenda_J7)
    plt.hist(vetor_erro_estimacao_amplitude_J15, bins = n_bins, color='green', range = [x_inf, x_sup], histtype = 'step', label = legenda_J15)
    plt.hist(vetor_erro_estimacao_amplitude_J19, bins = n_bins, color='red', range = [x_inf, x_sup], histtype = 'step', label = legenda_J19)
    
    # Definição do título do histograma.
    plt.title(f"Ocupação {n_ocupacao}", fontsize = 16)
    
    # Definição da legenda do histograma.
    plt.legend(fontsize = 14)

    # Criação de grid.
    plt.grid()

    # Exibição do gráfico.
    plt.show()

### --------------------------------------------------------------------------------------------------------------------------- ###

### ------------------ 4) CÁLCULO DOS DADOS ESTATÍSTICOS DO ERRO DE ESTIMAÇÃO PELO MÉTODO MLE GAUSSIANO ----------------------- ###

# Definição da função para o cálculo dos dados estatísticos erro de estimação para o plote do histograma.
def funcao_dado_estatistico_erro_estimacao_histograma(numero_janelamento, numero_amostras, vetor_amostras_sinais, vetor_amplitudes_referencia, vetor_dados_ruidos):
    
    # Chamada ordenada das funções.
        
    Sinais_Janelados = funcao_matriz_amostras_sinais_janelamento(numero_janelamento, numero_amostras, vetor_amostras_sinais)
        
    amplitudes_referencia_janeladas = funcao_vetor_parametro_referencia_janelado(numero_janelamento, numero_amostras, vetor_amplitudes_referencia)
        
    Sinais_Janelados_Treino, Sinais_Janelados_Teste = funcao_dados_treino_teste_histograma(Sinais_Janelados)
        
    amplitudes_referencia_janeladas_treino, amplitudes_referencia_janeladas_teste = funcao_dados_treino_teste_histograma(amplitudes_referencia_janeladas)
        
    Dados_Ruidos_Janelados = funcao_matriz_amostras_ruidos_janelamento(numero_janelamento, vetor_dados_ruidos)
        
    Dados_Ruidos_Janelados_Treino, Dados_Ruidos_Janelados_Teste = funcao_dados_ruidos_treino_teste_histograma(Dados_Ruidos_Janelados)
        
    Covariancia_Ruidos = funcao_matriz_covariancia(Dados_Ruidos_Janelados_Treino)
        
    pulso_referencia = funcao_pulso_referencia(numero_janelamento)
        
    pesos_MLE_gaussiano = funcao_calculo_pesos_MLE_gaussiano(pulso_referencia, Covariancia_Ruidos)
        
    amplitude_estimada_MLE_gaussiano = funcao_aplicacao_metodo_MLE_gaussiano(Sinais_Janelados_Teste, pesos_MLE_gaussiano)
        
    erro_estimacao_amplitude_MLE_gaussiano = funcao_erro_estimacao_amplitude(amplitudes_referencia_janeladas_teste, amplitude_estimada_MLE_gaussiano)
        
    media_erro_estimacao_amplitude_MLE_gaussiano, variancia_erro_estimacao_amplitude_MLE_gaussiano, desvio_padrao_erro_estimacao_amplitude_MLE_gaussiano = funcao_dados_estatisticos_erro_estimacao_amplitude(erro_estimacao_amplitude_MLE_gaussiano)

    return erro_estimacao_amplitude_MLE_gaussiano, media_erro_estimacao_amplitude_MLE_gaussiano, variancia_erro_estimacao_amplitude_MLE_gaussiano, desvio_padrao_erro_estimacao_amplitude_MLE_gaussiano

### ----------------------------------- 3) INSTRUÇÃO PRINCIPAL DO CÓDIGO ------------------------------------------------------ ###

# Definição da instrução principal do código.
def instrucao_principal_histograma_erro_estimacao_amplitude_MLE_gaussiano():
    
    # A variável n_ocupacao armazena o valor digitado da ocupação desejada no terminal pelo usuário.
    n_ocupacao = float(input("Digite o valor da ocupação desejada: "))

    # A variável valores_ocupacao é uma lista com os valores aceitáveis de ocupação de 0 até 100.
    valores_ocupacao = list(range(0,101,10))

    # Caso o valor digitado armazenado na variável n_ocupacao não estiver presente na lista valores_ocupacao.
    if n_ocupacao not in valores_ocupacao:
    
        # Exibição de uma mensagem de alerta de que a ocupação solicitada é inválida.
        print("\nNúmero de ocupação inválida!\n")
        # A execução do programa é interrompida.
        exit(1) 

    # O tipo da variável n_ocupacao é convertida para inteiro.
    # Obs.: essa conversão possibilita que a leitura do arquivo possa ser feita corretamente.
    n_ocupacao = int(n_ocupacao)
    
    # Impressão de mensagem no terminal.
    print("Opções de histogramas:\nA: histograma para um dado janelamento e ocupação.\nB: histogramas para os janelamentos 7, 15 e 19 para a ocupação desejada.")
    
    # A variável tipo_histograma armazena a string digitada pelo usuário.
    tipo_histograma = str(input("Digite a opção do histograma desejada: "))
    
    # A variável valores_histogramas é uma lista com os valores aceitáveis para a variável tipo_histograma.
    valores_histogramas = ["A", "B"]
    
    # Caso o valor digitado armazenado na variável tipo_histograma não estiver presente na lista valores_histogramas.
    if tipo_histograma not in valores_histogramas:
    
        # Exibição de uma mensagem de alerta de que a opção do tipo de histograma é inválida.
        print("A opção do tipo de histograma digitada é inválida!")
        print("------------------------------------------------------------------------------------------------------------------")
        # A execução do programa é interrompida.
        exit(1)
        
    Dados_OC = funcao_leitura_dados_ocupacao(n_ocupacao) 
    
    Dados_OC_Sem_Pedestal = funcao_retirada_pedestal(Dados_OC)
    
    amostras_sinais, amplitudes_referencia, fases_referencia = funcao_vetor_sinais_e_parametro_referencia(Dados_OC_Sem_Pedestal)
        
    n_amostras = len(amostras_sinais)
    
    dados_ruidos = funcao_leitura_dados_ruidos(n_ocupacao)
    
    # Caso a variável tipo_histograma seja "A".
    if tipo_histograma == "A":
    
        # A variável n_janelamento armazena a quantidade de janelamento especificada no terminal pelo usuário.
        n_janelamento = int(input("Digite a quantidade de janelamento: "))

        # A variável valores_janelamento é uma lista com os valores aceitáveis do janelamento de 7 até 19 com incremento de dois.
        valores_janelamento = list(range(7,20,2))

        # Caso o valor digitado armazenado na variável n_janelamento não estiver presente na lista valores_janelamento.
        if n_janelamento not in valores_janelamento:
    
            # Exibição de uma mensagem de alerta de que a quantidade de janelamento solicitada é inválida.
            print("Quantidade de janelamento inválida! Opções de janelamento: 7, 9, 11, 13, 15, 17, 19.")
            print("--------------------------------------------------------------------------------------------------------------------")
            # A execução do programa é interrompida.
            exit(1)
        
        erro_estimacao_amplitude_MLE_gaussiano, media_erro_estimacao_amplitude_MLE_gaussiano, variancia_erro_estimacao_amplitude_MLE_gaussiano, desvio_padrao_erro_estimacao_amplitude_MLE_gaussiano = funcao_dado_estatistico_erro_estimacao_histograma(n_janelamento, n_amostras, amostras_sinais, amplitudes_referencia, dados_ruidos)
        
        instrucao_histograma_A_erro_estimacao_amplitude_MLE_gaussiano(n_ocupacao, erro_estimacao_amplitude_MLE_gaussiano, media_erro_estimacao_amplitude_MLE_gaussiano, variancia_erro_estimacao_amplitude_MLE_gaussiano, desvio_padrao_erro_estimacao_amplitude_MLE_gaussiano)
    
    # Caso a variável tipo_histograma seja "B".
    elif tipo_histograma == "B":
        
        n_janelamento_J7 = 7
        
        n_janelamento_J15 = 15
        
        n_janelamento_J19 = 19
        
        # Chamada ordenada das funções.
        
        # Janelamento 7.
        
        erro_estimacao_amplitude_MLE_gaussiano_J7, media_erro_estimacao_amplitude_MLE_gaussiano_J7, variancia_erro_estimacao_amplitude_MLE_gaussiano_J7, desvio_padrao_erro_estimacao_amplitude_MLE_gaussiano_J7 = funcao_dado_estatistico_erro_estimacao_histograma(n_janelamento_J7, n_amostras, amostras_sinais, amplitudes_referencia, dados_ruidos)
        
        # Janelamento J15
        
        erro_estimacao_amplitude_MLE_gaussiano_J15, media_erro_estimacao_amplitude_MLE_gaussiano_J15, variancia_erro_estimacao_amplitude_MLE_gaussiano_J15, desvio_padrao_erro_estimacao_amplitude_MLE_gaussiano_J15 = funcao_dado_estatistico_erro_estimacao_histograma(n_janelamento_J15, n_amostras, amostras_sinais, amplitudes_referencia, dados_ruidos)
        
        # Janelamento J19
        
        erro_estimacao_amplitude_MLE_gaussiano_J19, media_erro_estimacao_amplitude_MLE_gaussiano_J19, variancia_erro_estimacao_amplitude_MLE_gaussiano_J19, desvio_padrao_erro_estimacao_amplitude_MLE_gaussiano_J19 = funcao_dado_estatistico_erro_estimacao_histograma(n_janelamento_J19, n_amostras, amostras_sinais, amplitudes_referencia, dados_ruidos)
        
        instrucao_histograma_B_erro_estimacao_amplitude_MLE_gaussiano(n_ocupacao, erro_estimacao_amplitude_MLE_gaussiano_J7, media_erro_estimacao_amplitude_MLE_gaussiano_J7, variancia_erro_estimacao_amplitude_MLE_gaussiano_J7, desvio_padrao_erro_estimacao_amplitude_MLE_gaussiano_J7, erro_estimacao_amplitude_MLE_gaussiano_J15, media_erro_estimacao_amplitude_MLE_gaussiano_J15, variancia_erro_estimacao_amplitude_MLE_gaussiano_J15, desvio_padrao_erro_estimacao_amplitude_MLE_gaussiano_J15, erro_estimacao_amplitude_MLE_gaussiano_J19, media_erro_estimacao_amplitude_MLE_gaussiano_J19, variancia_erro_estimacao_amplitude_MLE_gaussiano_J19, desvio_padrao_erro_estimacao_amplitude_MLE_gaussiano_J19)

### --------------------------------------------------------------------------------------------------------------------------- ###
  
# Chamada da instrução principal do código.
instrucao_principal_histograma_erro_estimacao_amplitude_MLE_gaussiano()

### --------------------------------------------------------------------------------------------------------------------------- ###

# Impressão de uma linha que representa o fim do programa.
print("\n----------------------------------------------------------------------------------------------------------------------------\n")

