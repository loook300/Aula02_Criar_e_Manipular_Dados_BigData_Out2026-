import pandas as pd 

vendas_roupas = pd.read_excel('./aula02/vendas_roupas.xlsx')

#print(vendas_roupas)

print(vendas_roupas)

print('\n\n Unidades vendidas no preiodo')
unidades_vendidas = vendas_roupas['Unidades Vendidas'].max()
print(vendas_roupas['Unidades Vendidas'].max()  )


print('Medias de preços dos produtos')
print(vendas_roupas['Faturamento Total (R$)'].mean() )


print('Maior valor')
print(vendas_roupas['Faturamento Total (R$)'].max() )


print('Menor valor')
print(vendas_roupas['Faturamento Total (R$)'].min )


print('Avaliação Baixa')
print(vendas_roupas['Satisfacao'] == 'BAIXO' )



print('Faturamento Acima da media ')

faturamento_total = vendas_roupas['Faturamento Total (R$)']
media_faturamento = unidades_vendidas / faturamento_total

print(media_faturamento)

