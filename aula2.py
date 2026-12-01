import re
import unicodedata


enunciados = [
    r"Determine as raízes do polinômio P(x) = x^2 - 5x + 6 usando \Delta.",
    r"Um bloco de 4,5 kg desliza com velocidade inicial de 10 m/s. Calcule \frac{mv^2}{2}.",
    r"Calcule o limite \lim_{x \to 0} \frac{\sin(x)}{x} para x real.",
]

stop_words = {"as", "os", "do", "da", "de", "um", "uma", "com", "para", "que"}

def tokenizar_enunciado(texto: str, stop_words: set[str]) -> list [str]:
    enunciado = texto.lower()

    enunciado = "".join(c for c in unicodedata.normalize("NFKD", enunciado) if not unicodedata.combining(c))

    enunciado = re.sub(r"\d+(?:[.,]\d+)?", " <num> ", enunciado)

    tokens = re.findall(r"\\[a-z]+|<num>|[a-z]{2,}", enunciado)

    

    words_enunciado = [t for t in tokens if t not in stop_words]
       

    return words_enunciado




def construir_vocabulario(textos: list[str], stop_words: str) -> dict[str, int]:


    wordsdb: dict[str, int] = {"<PAD>" : 0, "<UNK>":1}
    cont=2

    
    

    for enunciado in textos:

        palavras =tokenizar_enunciado(enunciado,stop_words)

        for palavra in palavras:

           

          #O(1)

           wordsdb[palavra] = cont
           cont +=1

    return wordsdb


if __name__ == "__main":

 vocab = construir_vocabulario(enunciados, stop_words)
 print(vocab)
 print(f"Total de palavras unicas: {len(vocab)}")

