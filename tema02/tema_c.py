import seaborn as sns
import matplotlib.pyplot as plt

# Date
tips = sns.load_dataset('tips')

# Figură cu 4 subploturi
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Dashboard Tips', fontsize=16)

# 1. Scatter
for sex, culoare in [('Male', 'blue'), ('Female', 'red')]:
    subset = tips[tips['sex'] == sex]
    axes[0, 0].scatter(subset['total_bill'], subset['tip'], 
                      color=culoare, label=sex, alpha=0.6)
axes[0, 0].set_xlabel('Total bill')
axes[0, 0].set_ylabel('Tip')
axes[0, 0].legend()
axes[0, 0].set_title('total_bill vs tip')

# 2. Boxplot
sns.boxplot(data=tips, x='day', y='total_bill', 
            order=['Thur', 'Fri', 'Sat', 'Sun'], ax=axes[0, 1])
axes[0, 1].set_title('total_bill per day')

# 3. Histogramă
sns.histplot(data=tips, x='tip', hue='time', kde=True, ax=axes[1, 0])
axes[1, 0].set_title('tip distribution')

# 4. Barplot
sns.barplot(data=tips, x='day', y='tip', 
            order=['Thur', 'Fri', 'Sat', 'Sun'], 
            errorbar='ci', ax=axes[1, 1])
axes[1, 1].set_title('tip mediu per day')

# Salvare și afișare
plt.tight_layout()
plt.savefig('dashboard.png', dpi=150)
plt.show()

print("Dashboard salvat ca 'dashboard.png'")