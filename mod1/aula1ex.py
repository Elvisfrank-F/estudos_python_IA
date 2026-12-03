# Lista de dicionários (pense como um vector<struct Questao>)
dataset = [
    {
        "enunciado": "Determine as raizes reais do polinomio P(x) = x^3 - 6x^2 + 11x - 6.",
        "disciplina": "Matematica",
        "assunto": "Polinomios",
        "dificuldade": "Medio",
    },
    {
        "enunciado": "Um movel parte do repouso com aceleracao constante. Calcule o tempo usando a equacao horaria.",
        "disciplina": "Fisica",
        "assunto": "Cinematica",
        "dificuldade": "Facil",
    },
    {
        "enunciado": "A trajetoria parabolica de um projetil obedece a uma equacao cujas raizes indicam o alcance.",
        "disciplina": "Fisica",
        "assunto": "Cinematica",
        "dificuldade": "Dificil",
    },
]


# Tentativa ingênua baseada em regras (Programação Tradicional)

def classificador_regras(texto: str) -> str:
    texto_limpo = texto.lower()
    if "polinomio" in texto_limpo or "raizes" in texto_limpo:
        return "Matematica";
    if "aceleracao" in texto_limpo or "projetil" in texto_limpo:
        return "Fisica";
    return "Desconhecida";

for i, item in enumerate(dataset):
    previsao = classificador_regras(item["enunciado"])
    real = item["disciplina"]
    print(f"Questão {i + 1} | Previsto: {previsao:10} | Real: {real}")