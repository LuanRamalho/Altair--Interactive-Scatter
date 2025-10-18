import altair as alt
import pandas as pd
import numpy as np

# 1. Cria o DataFrame com 50 pontos aleatórios (números de distribuição normal)
df = pd.DataFrame(np.random.randn(50, 2),
                  columns=['x', 'y'])

# 2. Cria o objeto do gráfico
chart = alt.Chart(df).mark_circle(size=100).encode(
    x='x',
    y='y',
    color='y',  # Colore os círculos com base no valor da coluna 'y', criando o gradiente
    tooltip=['x', 'y'] # Adiciona um tooltip para mostrar os valores ao passar o mouse
)

# 3. Exibe o gráfico em uma nova aba do navegador
chart.save('meu_grafico.html')