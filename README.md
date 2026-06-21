📊 Detecção de Anomalias em Transações

Projeto simples em Python que identifica possíveis anomalias em transações financeiras usando estatística básica.

🚀 Objetivo

Demonstrar como técnicas simples de análise de dados podem ser usadas para detectar valores fora do padrão, que podem indicar comportamentos suspeitos ou possíveis fraudes.

🧠 Como funciona

O projeto utiliza:

Média das transações
Desvio padrão
Z-Score

Se uma transação estiver muito distante da média (Z-Score > 3 ou < -3), ela é marcada como anomalia.

🛠️ Tecnologias utilizadas
Python 3
NumPy
📂 Estrutura
detecao_anomalias.py
▶️ Como executar
Instale o Python 3
Instale a biblioteca necessária:
pip install numpy
Execute o script:
python detecao_anomalias.py
📌 Exemplo de saída
Média: 220.45
Desvio padrão: 650.32

🚨 Anomalia detectada: R$ 1000
🚨 Anomalia detectada: R$ 3000
📈 Aprendizados
Estatística aplicada a dados reais
Introdução à detecção de anomalias
Lógica básica de Data Science com Python
📄 Licença

Projeto livre para fins de estudo.