import torch


disciplinas = ["Matematica", "Fisica", "Quimica"]


X = torch.tensor([

[0.8, 0.0, 0.0, 0.2],

[0.0, 0.9, 0.0, 0.2],

[0.1, 0.0, 0.8, 0.2]

], dtype=torch.float32)


W = torch.tensor([

[ 2.5, -1.0, -1.0, 0.1], # Linha 0: Matematica

[-1.0, 2.5, -1.0, 0.1], # Linha 1: Fisica

[-1.0, -1.0, 2.5, 0.1], # Linha 2: Quimica

], dtype=torch.float32)


b = torch.tensor([5.0, 0.0, 0.0], dtype=torch.float32)


logists = X @ W.T + b


probs = torch.softmax(logists, dim=1)


print(f"valor das linhas: {probs.sum(dim=1)}")


previsoes = torch.argmax(probs, dim=1)


for i, idx_tensor in enumerate(previsoes):

 idx = idx_tensor.item()

 nome = disciplinas[idx]

 confianca = probs[i, idx].item() * 100

 print(f"Questão {i}: {nome} ({confianca:.1f}%")