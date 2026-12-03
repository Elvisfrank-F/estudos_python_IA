import torch

# 2 questões x 3 palavras (float32)
X = torch.tensor([
    [1.0, 0.0, 0.5],
    [0.0, 1.0, 0.5],
], dtype=torch.float32)

# Pesos: 2 classes (Mat, Fis) x 3 palavras
W = torch.tensor([
    [ 2.0, -1.0,  0.1],  # Pesos para Matemática
    [-1.0,  2.0,  0.1],  # Pesos para Física
], dtype=torch.float32)

b = torch.tensor([0.0, 0.0], dtype=torch.float32)  # Shape (2,)

# Produto matricial (2x3) @ (3x2) -> (2x2), + broadcasting de b (2,)
logits = X @ W.T + b

# Softmax ao longo de dim=1 (aplica por linha, ou seja, entre as classes de cada questão)
probs = torch.softmax(logits, dim=1)

# argmax ao longo de dim=1 (índice da maior probabilidade em cada linha)
previsoes = torch.argmax(probs, dim=1)

print("Shape de X:", X.shape, "| dtype:", X.dtype)
print("Logits:\n", logits)
print("Probabilidades:\n", probs)
print("Índices previstos:", previsoes)