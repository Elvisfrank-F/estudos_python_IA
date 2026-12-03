from mod1.aula2 import tokenizar_enunciado, construir_vocabulario
import math

def codificar_sequencia(texto: str, vocab: dict[str, int], stop_words: set[str], tam_max: int) -> list[int]:
    tokens = tokenizar_enunciado(texto, stop_words)

    ids = [vocab.get(token, vocab["<UNK>"]) for token in tokens]

    if len(ids) > tam_max:
        return ids[:tam_max];

    complete = tam_max - len(ids);
    return ids + [vocab["<PAD>"]] * complete;

def criar_matriz_bow(enunciados: list[str], vocab: dict[str, int], stop_words: set[str]) -> list[list[int]]:

    matriz_retorno: list[list[int]] = [];
    unk_id = vocab["<UNK>"];

    for enunciado in enunciados:

        vetor: list[int] = [0] * len(vocab);
        
        tokens = tokenizar_enunciado(enunciado, stop_words);

        for token in tokens:
            idx = vocab.get(token, unk_id);
            vetor[idx] +=1;

        matriz_retorno.append(vetor);

    return matriz_retorno;


def calcular_tfidf(matriz_bow: list[list[int]]) -> list[list[float]]:
    n_q = len(matriz_bow)
    n_v = len(matriz_bow[0])

    # Etapa 1: Calcular o IDF de cada coluna (palavra)
    idfs = [0.0] * n_v
    for j in range(n_v):
        df = 0
        for i in range(n_q):
            if matriz_bow[i][j] > 0:
                df += 1
        idfs[j] = math.log((n_q + 1) / (df + 1)) + 1

    # Etapa 2: Calcular o TF de cada questão e multiplicar pelo IDF
    matriz_tfidf: list[list[float]] = []
    for linha in matriz_bow:
        total_tokens = sum(linha)

        if total_tokens == 0:
            matriz_tfidf.append([0.0] * n_v)
        else:
            nova_linha = []
            for j in range(n_v):
                tf = linha[j] / total_tokens
                nova_linha.append(round(tf * idfs[j], 4))
            matriz_tfidf.append(nova_linha)

    return matriz_tfidf

    








    
    


stop_words = {"as", "os", "do", "da", "de", "um", "uma", "com", "para", "que", "em", "na", "no"}

questoes_treino = [
    r"Calcule as raízes reais do polinômio P(x) = x^2 - 5x + 6.",
    r"Calcule o resto da divisão do polinômio P(x) por x - 2.",
    r"Calcule a velocidade média de um bloco com atrito desprezível.",
    r"Calcule a aceleração do bloco sabendo que há força de atrito.",
]



questao_nova = r"Determine a energia cinética usando a equação de Torricelli."

if __name__ == "__main__":

   vocab = construir_vocabulario(questoes_treino, stop_words)


   matriz_bow = criar_matriz_bow(questao_nova,vocab,stop_words)

   matriz_pesos = calcular_tfidf(matriz_bow)

   print(matriz_pesos)




   

             
       
       
       




    


