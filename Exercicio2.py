import pandas as pd 
 
df = pd.read_csv("vendas_dataorganized.csv")

média_vendas_mes = df['Vendas_Mes'].mean ()
mediana_horas_extras = df["Horas_Extras"].median()
assimetria_coluna_salario = df["Salario"].skew()



print(média_vendas_mes)
print(mediana_horas_extras)
print(assimetria_coluna_salario)