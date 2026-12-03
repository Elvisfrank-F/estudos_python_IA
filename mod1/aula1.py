enunciados = [
    "Calcule a velocidade media do carro.",
    "Determine as raizes do polinomio.",
    "Calcule o tempo de queda do corpo, desprezando o atrito.",
    "O polinomio possui tres raizes reais."
]

def construir_vocabulario(textos: list[str]) -> dict[str, int]:
    """
    Regras:
    1. Converta cada texto para letras minusculas (.lower()).
    2. Remova pontos finais (.) e virgulas (,) usando .replace().
    3. Separe o texto em palavras usando .split().
    4. Crie um dicionario onde cada palavra unica recebe um ID inteiro sequencial
       comecando em 0 (ex: {'calcule': 0, 'a': 1, 'velocidade': 2, ...}).
    """
    # Seu codigo aqui

    stop_words = {"os", "as", "a", "o", "do","de"}

    wordsdb: dict[str, int] = {}
    cont=0

    
    #O(n²) ?

    for enunciado in textos:
        en = enunciado.lower().replace(",","").replace(".", "")
        palavras = en.split()

        for palavra in palavras:

          #O(1)
          
          if palavra not in wordsdb and palavra not in stop_words:
            wordsdb[palavra] = cont
            cont +=1

    return wordsdb


    pass

vocab = construir_vocabulario(enunciados)
print(vocab)
print(f"Total de palavras unicas: {len(vocab)}")

