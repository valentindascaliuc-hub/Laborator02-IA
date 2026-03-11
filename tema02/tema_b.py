import seaborn as sns
import pandas as pd

# Încărcăm datele
tips = sns.load_dataset('tips')

# Cerința 1
print("Dimensiune:", tips.shape)
print("\nTipuri date:\n", tips.dtypes)
print("\nStatistici:\n", tips.describe())

# Cerința 2
print("\nBacșiș mediu/zi:\n", tips.groupby('day')['tip'].mean())
print("\nBacșiș mediu/sex:\n", tips.groupby('sex')['tip'].mean())

# Cerința 3
tips['procent'] = (tips['tip'] / tips['total_bill'] * 100).round(2)
print("\nAm adăugat coloana 'procent'")

# Cerința 4
print("\nTop 5:\n", tips.nlargest(5, 'procent')[['total_bill', 'tip', 'procent']])

# Cerința 5
print("\nMese pe zi și fumători:\n", tips.groupby(['day', 'smoker']).size().unstack())