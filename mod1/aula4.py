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
    r"\[A=\begin{pmatrix} 2 & -1 & 3\\0 & 4 & 5\end{pmatrix},\] determine a ordem da matriz e o elemento $a_{23}$.]",
    r"Se $f(x)=3x+1$ e $g(x)=\dfrac{x-1}{3}$, mostre que uma delas é a função inversa da outra calculando $f(g(x))$ e $g(f(x))$.",
    r"Em um circuito, três resistores R1, R2 e R3 estão conectados em série. Suas resistências são 20 Ω, 30 Ω e 40 Ω, respectivamente. Qual é a resistência equivalente do circuito?",
    r"Um ponto P está localizado a uma distância r = 0,2 m de uma carga elétrica puntiforme de Q = 4 μC. Qual é a magnitude do vetor campo elétrico (E) nesse ponto?",
    r"Ao lançar um dado comum de 6 faces (numeradas de 1 a 6), qual é a probabilidade de obter um número primo?",
    r"Um elemento químico X possui número atômico Z = 17. Qual é a sua localização correta (período e família/grupo) na Tabela Periódica atual?",
    r"Qual das substâncias abaixo apresenta tipicamente ligação iônica em condições ambiente?",
    r"Considere um circuito elétrico simples, composto por uma bateria, um resistor de 20 Ω. Se a bateria fornece uma diferença de potencial de 120 V, qual será a corrente elétrica que passa pelo circuito?",
    r"Na reação balanceada de síntese da água: 2 H₂ (g) + O₂ (g) → 2 H₂O (l), quantos mols de água (H₂O) são produzidos a partir de 2 mols de gás hidrogênio (H₂), considerando rendimento de 100%?" 
   
]
disciplinas_treino = [
    "Matematica", "Matematica", "Matematica",
    "Fisica", "Fisica", "Fisica",
    "Quimica", "Quimica", "Quimica", "Matematica", "Matematica",
    "Fisica", "Fisica", "Matematica", "Quimica", "Quimica",
    "Fisica", "Quimica"
]

def classificar_questao(texto: str, vetorizador: TfidfVectorizer, modelo: LogisticRegression) -> None:
    X_novo = vetorizador.transform([texto])

    previsao = modelo.predict(X_novo)[0]
    probabilidades = modelo.predict_proba(X_novo)[0]

    print(f"Previsão: {previsao}")
    for classe, prob in zip(modelo.classes_, probabilidades):
        print(f" {classe:12s}: {prob * 100:.1f}%")

    

if __name__ == "__main__":

  vetorizar = TfidfVectorizer(
    tokenizer= lambda texto: tokenizar_enunciado(texto, stop_words),
    token_pattern=None, 
    lowercase= False
  )

  X_treino = vetorizar.fit_transform(enunciados_treino)

  modelo = LogisticRegression()
  modelo.fit(X_treino, disciplinas_treino)

  questoes_novas_testes = [
    r"Em um circuito elétrico, um resistor de 50 Ω está conectado a uma fonte de 10 V. Qual é a potência dissipada no resistor?", #fisica
    r"Um capacitor de 20 μF é carregado com uma carga de 50 μC. Qual é a voltagem no capacitor?",  # Fisica
    r"Ao lançar duas moedas honestas ao mesmo tempo, qual é a probabilidade de obter exatamente uma cara (C) e uma coroa (K)?", #Matematica
    r"O triplo de um número somado com 14 é igual a 50. Que número é esse?", #Matematica
    r"Considere a reação de formação do óxido de magnésio representada pela equação balanceada: 2 Mg (s) + O₂ (g) → 2 MgO (s). Qual é a massa de óxido de magnésio (MgO) produzida, em gramas, a partir da reação completa de 12 g de magnésio metálico (Mg)? (Dados: Massas molares em g/mol: Mg = 24; O = 16; MgO = 40)."# quimica

]

  for enunciado in questoes_novas_testes:

   classificar_questao(enunciado, vetorizar, modelo)
   print("\n\n\n")


palavras = vetorizar.get_feature_names_out()
pesos = modelo.coef_

for i, disciplina in enumerate(modelo.classes_):
   pesos_disciplina = pesos[i]

   pares = zip(palavras, pesos_disciplina)

   top_3 = sorted(pares, key=lambda par: par[1], reverse=True)[:3]

   print(f"Top 3 palavras para {disciplina}")
   for palavra, peso in top_3:
      print(f" {palavra:15s}: {peso:+.4f}")
   print()

