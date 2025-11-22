# Universidade do Estado do Rio de Janeiro - UERJ.
# Instituto Politécnico - IPRJ.
# Programa de Pós-graduação em Modelagem Computacional - PPGMC - Doutorado.
# EXPERIMENTO ATLAS - Reconstrução de sinal pelo método baseado no Estimador de Máxima Verossimilhança (Maximum Likelihood Estimator - MLE) gaussiano.
# Autor: Guilherme Barroso Morett.
# Data: 22 de novembro de 2025.

# Objetivo do código: método baseado no Estimador de Máxima Verossimilhança (Maximum Likelihood Estimator - MLE) gaussiano.

"""

Organização do código:

Funções presentes:

1) Função para o cálculo dos pesos do método MLE gaussiano.
Entrada: vetor da função pulso de referência e matriz de covariância do ruído.
Saída: vetor de pesos pelo método MLE gaussiano.

2) Funçao para a aplicação do método MLE gaussiano.
Entrada: vetor de amostras de sinais empilhados e vetor de pesos pelo método MLE gaussiano.
Saída: vetor da amplitude estimada pelo método MLE gaussiano.

"""

# Importação da biblioteca.
import numpy as np

### ------------------------------------ 1) CÁLCULO DE PESOS PELO MÉTODO MLE GAUSSIANO ---------------------------------------- ###

# Definição da função para o cálculo dos pesos pelo método MLE gaussiano.
def funcao_calculo_pesos_MLE_gaussiano(vetor_pulso_referencia_treino, Matriz_Covariancia_Ruidos):
    
    # A variável Matriz_Inversa_Covariancia_Ruido recebe a matriz inversa da matriz de covariância de ruídos.
    Matriz_Inversa_Covariancia_Ruidos = np.linalg.inv(Matriz_Covariancia_Ruidos)
    
    # A variável vetor_transposto_pulso_referencia_treino recebe o vetor transposto do vetor da função pulso de referência da etapa de treino.
    vetor_transposto_pulso_referencia_treino = np.transpose(vetor_pulso_referencia_treino)
    
    # Cálculo do vetor de pesos pelo método MLE gaussiano.
    vetor_pesos_MLE_gaussiano = (np.dot(Matriz_Inversa_Covariancia_Ruidos, vetor_pulso_referencia_treino)) / (np.dot((np.dot(vetor_transposto_pulso_referencia_treino, Matriz_Inversa_Covariancia_Ruidos)), vetor_pulso_referencia_treino))

    # A função retorna o vetor de pesos pelo método MLE gaussiano.
    return vetor_pesos_MLE_gaussiano

### --------------------------------------------------------------------------------------------------------------------------- ###

### ------------------------------------------ 2) APLICAÇÃO DO MÉTODO MLE GAUSSIANO ---------------------------------------------- ###

# Definição da função para a aplicação do método MLE gaussiano.
def funcao_aplicacao_metodo_MLE_gaussiano(Matriz_Janelada_Sinais_Teste, vetor_pesos_MLE_gaussiano):
    
    # Cálculo do vetor da amplitude estimada pelo método MLE gaussiano.
    vetor_amplitude_estimada_MLE_gaussiano = np.dot(Matriz_Janelada_Sinais_Teste, vetor_pesos_MLE_gaussiano)
    
    # A função retorna a lista com o vetor da amplitude estimada pelo método MLE gaussiano.
    return vetor_amplitude_estimada_MLE_gaussiano
    
### --------------------------------------------------------------------------------------------------------------------------- ###
        
    
    