import pandas as pd
from scipy.stats import skew

df = pd.read_excel('Vendas_empresas.xlsx')



assimetria_coluna = df["Salario"].skew() 
valor_curtose = df['Salario'].kurtosis()

print(df)
print(valor_curtose)
#print(assimetria_coluna)


assimetria_coluna_Vendas_Mes = df["Vendas_Mes"].skew() 


print(assimetria_coluna_Vendas_Mes)