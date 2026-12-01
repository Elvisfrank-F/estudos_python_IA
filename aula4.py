from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from aula2 import tokenizar_enunciado

stop_words = {"as", "os", "do", "da", "de", "um", "uma", "com", "para", "que", "em", "na", "no", "por", "se"}

# 1. Dados de treino (X = enunciados, y = rótulos)
enunciados_treino = [
    r"Determine as raízes reais do polinômio P(x) = x^2 - 5x + 6.",
    r"Calcule o resto da divisão do polinômio por x - 2 usando Briot-Ruffini.",
    r"Resolva a equação matricial calculando o determinante da matriz.",
    r"Calcule a velocidade média de um bloco com atrito desprezível.",
    r"Um projétil é lançado com aceleração da gravidade de 10 m/s^2.",
    r"Determine a força resultante sobre um corpo em plano inclinado.",
    r"Calcule o pH de uma solução aquosa de ácido clorídrico.",
    r"Determine a massa molar e o número de mols na reação de combustão.",
    r"Equilibre a equação química identificando o agente oxidante.",
    r""
]

disciplinas_treino = [
    "Matematica", "Matematica", "Matematica",
    "Fisica", "Fisica", "Fisica",
    "Quimica", "Quimica", "Quimica",
]