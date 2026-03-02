import seaborn as sns
import matplotlib.pyplot as plt

# Date
iris = sns.load_dataset('iris')

# 1. Pairplot
pair = sns.pairplot(iris, hue='species', diag_kind='kde')
pair.fig.suptitle('Iris Pairplot', y=1.02)
plt.savefig('pairplot.png')
plt.show()

# 2. Violinplot-uri (1×4)
fig, axes = plt.subplots(1, 4, figsize=(16, 4))
fig.suptitle('Iris Violinplots')

variabile = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']

for i, var in enumerate(variabile):
    sns.violinplot(data=iris, x='species', y=var, ax=axes[i])
    axes[i].set_title(var)

plt.tight_layout()
plt.savefig('violinplots.png')
plt.show()

print("✅ Gata! Am salvat pairplot.png și violinplots.png")