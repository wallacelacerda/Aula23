import pandas as pd
from scipy.stats import skew

df = pd.read_csv("vendas_dataorganized.csv")

valor_curtose_salario = df['Salario'].kurtosis()

print(df)
print(valor_curtose_salario)
