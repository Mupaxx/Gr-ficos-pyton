import matplotlib.pyplot as plt

# 1 Tendência de Estoque Diário
dias = [1, 2, 3, 4, 5, 6, 7]
estoque_dia = [100, 95, 110, 105, 120, 115, 130]

plt.figure(figsize=(6, 4))
plt.plot(dias, estoque_dia, marker='o', color='b', label='Estoque')
plt.title('Tendência de Estoque Diário')
plt.xlabel('Dia da Semana')
plt.ylabel('Quantidade em Estoque')
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.show()

# 2 Comparação de Produtos
produtos = ['Teclado', 'Mouse', 'Monitor', 'Webcam']
quantidades = [50, 75, 30, 60]

plt.figure(figsize=(6, 4))
plt.bar(produtos, quantidades, color=['#1f77b4', '#ff7f0e', '#2ca02c', '#9467bd'])
plt.title('Comparação de Produtos em Estoque')
plt.xlabel('Produto')
plt.ylabel('Quantidade em Estoque')
plt.show()

# 3 Proporção de Categorias
categorias = ['Eletrônicos', 'Vestuário', 'Alimentos']
valores = [15000, 8000, 5000]

plt.figure(figsize=(6, 6))
plt.pie(valores, labels=categorias, autopct='%1.1f%%', startangle=90,
        colors=['#66b3ff', '#99ff99', '#ffcc99'])
plt.title('Proporção de Valor em Estoque por Categoria')
plt.show()

# 4 Preço vs. Quantidade
precos = [50, 120, 300, 80, 20]
estoque_itens = [80, 25, 10, 70, 150]

plt.figure(figsize=(6, 4))
plt.scatter(precos, estoque_itens, color='red', label='Itens')
plt.title('Relação entre Preço e Quantidade em Estoque')
plt.xlabel('Preço Unitário (R$)')
plt.ylabel('Quantidade em Estoque')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()
