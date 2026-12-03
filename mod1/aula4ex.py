from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from mod1.aula2 import tokenizar_enunciado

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
]

disciplinas_treino = [
    "Matematica", "Matematica", "Matematica",
    "Fisica", "Fisica", "Fisica",
    "Quimica", "Quimica", "Quimica",
]

#2. Vetorizador TF-IDF usando SEU tokenizador da Aula 2

vetorizador = TfidfVectorizer(
    tokenizer=lambda texto: tokenizar_enunciado(texto, stop_words),
    token_pattern=None, #Desliga o regex padrão para usar o tokenizer_enunciado
    lowercase=False #Tokenizer ja converte para minusculas
)

# Fit_transform: aprende o vocabulario + IDFs e já devolde a matrix TF-IDF
X_treino = vetorizador.fit_transform(enunciados_treino)

#3. Treinando o classificador linear (ajusta os pesos w e b)
modelo = LogisticRegression()
modelo.fit(X_treino, disciplinas_treino)

#4. Testando em uma questão que a IA nunca viu
nova_questao = [r"Um bloco cai sob ação da gravidade; calcule a velocidade final."]
X_novo = vetorizador.transform(nova_questao) #ATENÇÃO: só transform(), NUNCA fit_transform() no teste

previsao = modelo.predict(X_novo)[0]

probabilidades = modelo.predict_proba(X_novo)[0]

print(f"Previsão: {previsao}")
for classe, prob in zip(modelo.classes_, probabilidades):
    print(f" {classe:12s}: {prob * 100:.1f}%")


