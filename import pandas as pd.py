import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("c:/Users/asus/Desktop/data_case_study/Ultimate_Memory_Shortage_Crisis.csv")     #attribuisce a df il file del dataset

print(df.head())
print(df.shape)
print(df.columns)

cols = [                                                    #crea una lsita chiamata cols
    "price_usd",
    "price_per_gb",
    "capacity_gb",
    "speed_mts",
    "cas_latency",
    "voltage",
    "true_latency_ns",
    "bandwidth_per_dollar",
    "latency_value_index",
    "speed_premium_ratio",
    "global_inventory_weeks",
    "fab_utilization_rate"
]
corr = df[cols].corr(numeric_only=True)                     #numeric_only=True: Serve a dire a Python di ignorare colonne con testi o date, concentrandosi solo sui numeri (altrimenti darebbe errore)
print(corr["price_usd"].sort_values(ascending=False))       #con questo comando selezioni solo la colonna del prezzo.

"""
plt.figure(figsize=(10, 5))
sns.barplot(x=corr["price_usd"].sort_values(ascending=False).index,
            y=corr["price_usd"].sort_values(ascending=False).values,
            color="steelblue")
plt.xticks(rotation=45, ha="right")
plt.title("Correlazione con price_usd")
plt.tight_layout()
plt.show()
"""""
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='capacity_gb', y='price_usd', alpha=0.5)
plt.title('Price vs Capacity')
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='speed_mts', y='price_usd', alpha=0.5)
plt.title('Price vs Speed')
plt.tight_layout()
plt.show() 

plt.figure(figsize=(10, 6))                                                             #insterito log per migliorare la visibilita e leggibilita
sns.scatterplot(data=df, x='speed_mts', y='price_usd', alpha=0.5)
plt.yscale('log')
plt.title('Price vs Speed - log scale')
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 6))                                                             #insertio un hue per migliorare ulteriolmente leggitibilita
sns.scatterplot(data=df, x='speed_mts', y='price_usd', hue='generation', alpha=0.6)
plt.yscale('log')
plt.title('Price vs Speed by Generation')
plt.tight_layout()
plt.show()
#The initial scatter plots showed strong price dispersion and several apparent inconsistencies between performance and price. After applying a log scale and trimming extreme outliers for visualization, it became clear that RAM pricing is influenced by multiple interacting factors rather than performance alone.”


plt.figure(figsize=(10, 5))
sns.boxplot(data=df, x='generation', y='price_usd')
plt.xticks(rotation=45)
plt.yscale('log')
plt.title('Price by Generation')
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 5))
sns.boxplot(data=df, x='market_segment', y='price_usd')
plt.xticks(rotation=45, ha='right')
plt.yscale('log')
plt.title('Price by Market Segment')
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))                          #ecc (error correcting code)
sns.boxplot(data=df, x='is_ecc', y='price_usd')
plt.yscale('log')
plt.title('Price by ECC')
plt.tight_layout()
plt.show()