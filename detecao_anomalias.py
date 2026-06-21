import numpy as np

# Simulação de transações (em R$)
transacoes = np.array([
    50, 60, 55, 52, 48, 62, 58, 57, 59, 61,
    1000, 45, 53, 56, 54, 49, 3000
])

# Média e desvio padrão
media = np.mean(transacoes)
desvio = np.std(transacoes)

print(f"Média: {media:.2f}")
print(f"Desvio padrão: {desvio:.2f}\n")

# Detectando anomalias
anomalias = []

for t in transacoes:
    z_score = (t - media) / desvio
    
    if abs(z_score) > 3:
        anomalias.append(t)
        print(f"🚨 Anomalia detectada: R$ {t} (Z-score: {z_score:.2f})")

if not anomalias:
    print("Nenhuma anomalia encontrada.")