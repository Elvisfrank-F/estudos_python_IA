import torch
import torch.nn.functional as F

disciplinas = ["Matematica", "Fisica", "Quimica"]

X = torch.tensor([

[0.8, 0.0, 0.0, 0.2],

[0.0, 0.9, 0.0, 0.2],

[0.1, 0.0, 0.8, 0.2]

], dtype=torch.float32)

y = torch.tensor([0,1,2],)

torch.manual_seed(42)

W = torch.randn(3, 4, requires_grad= True)
b = torch.zeros(3, requires_grad= True)

lr: float = 0.5

for epoca in range(100):
    logits = X @ W.T + b

    loss = F.cross_entropy(logits, y)

    loss.backward()

    with torch.no_grad():
        W -= lr * W.grad
        b -= lr * b.grad

        W.grad.zero_()
        b.grad.zero_()
    if epoca % 20 == 0:
        print(f"Epoca: {epoca} \n loss: {loss}")


with torch.no_grad():
    logits = X @ W.T + b
    probs = torch.softmax(logits, dim=1)
    previsoes = torch.argmax(probs, dim=1)

for i, idx_tensor in enumerate(previsoes):
    idx = idx_tensor.item()

    nome = disciplinas[idx]

    confianca = probs[i, idx].item() * 100

    print(f"Questão {i}: {nome} ({confianca:.1f}%)")

