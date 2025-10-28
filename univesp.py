import streamlit as st

import pandas as pd
import plotly.express as px

st.set_page_config(layout='wide')

def formatar_moeda(valor):
    return f"R$ {valor:,.2f}".replace(",", "v").replace(".", ",").replace("v", ".")


st.title('Univesp - DRP14-Projeto Integrador em Computação IV-Turma 001')

aba1, aba2, aba3, aba4, aba5 = st.tabs(['Dados Carregados', 'Análise de Vendas', 'Regressão Linear', 'Análise de Estoque', 'Insights: Ajustes do Estoque X Vendas com base na Regressão Linear'])

with aba1:

    # Caminho do arquivo
    # caminho = r"C:\Users\adria\Downloads\trabalho-univesp\manipulacao2.csv"
    caminho = "./manipulacao2prod.csv"

    # caminho_estoque = r"C:\Users\adria\Downloads\trabalho-univesp\manipulacao-estoque.csv"
    caminho_estoque = "./manipulacao-estoque-prod.csv"


    # caminho_resultado = r"C:\Users\adria\Downloads\trabalho-univesp\manipulacao-resultado.csv"
    caminho_resultado = "./manipulacao-resultado-prod.csv"

    st.write("Dados de Vendas:")
    dados = pd.read_csv(caminho, sep=None, engine="python")
    st.dataframe(dados.head())
    
    # st.dataframe(dados) 

    st.write("Dados de Estoques:")
    dados_estoque = pd.read_csv(caminho_estoque, sep=None, engine="python")
    st.dataframe(dados_estoque.head()) 



    # 1️⃣ Converte com hora incluída
    dados['Data'] = pd.to_datetime(
        dados['Data'],
        format='%d/%m/%Y %H:%M',
        errors='coerce'   # evita erro se houver valor inválido
    )

    # 2️⃣ Remove a parte da hora (mantém só a data)
    # dados['Data'] = dados['Data'].dt.date


    coluna_valor = ' Valor Correto '
    # Converte a coluna para numérica (substituindo vírgula por ponto)
    dados[coluna_valor] = (
        dados[coluna_valor]
        .astype(str)          # garante que tudo é string
        .str.replace(",", ".", regex=False)  # troca vírgula por ponto
        .astype(float)        # converte para número real
    )

with aba2:
    # Soma



    # perfil dos clientes
    perfil = dados.groupby('Sexo')[[coluna_valor]].count().sort_values(coluna_valor, ascending=False)

    fig_perfil = px.bar(perfil,
                                    text_auto=True, 
                                    title = 'Perfil dos clientes - Quantidade')

    fig_perfil.update_layout(yaxis_title = 'Quantidade')

    st.plotly_chart(fig_perfil)




    perfil_idade = dados.groupby('Idade')[[coluna_valor]].count().sort_values(coluna_valor, ascending=False)

    fig_perfil_idade = px.bar(perfil_idade,
                                    text_auto=True, 
                                    title = 'Perfil dos clientes - Idade')

    fig_perfil_idade.update_layout(yaxis_title = 'Quantidade por Idade')

    st.plotly_chart(fig_perfil_idade)




    soma_total = dados[coluna_valor].sum().round(2)
    
    st.write("Total de Vendas no Período Analisado:", formatar_moeda(soma_total) )    



    # receita por sexo
    perfil = dados.groupby('Sexo')[[coluna_valor]].sum().sort_values(coluna_valor, ascending=False)

    fig_perfil = px.bar(perfil,
                                    text_auto=True, 
                                    title = 'Receita por Perfil dos clientes por sexo ')

    fig_perfil.update_layout(yaxis_title = 'Receita por sexo')

    st.plotly_chart(fig_perfil)    




    st.metric('Categorias de Receita Mapeadas', dados['Categoria'].nunique())

    st.write("Descrição das Categorias:")
    st.write(dados['Categoria'].unique())


    # receita mensal
    receita_mensal = dados.set_index('Data').groupby(pd.Grouper(freq = 'ME'))[coluna_valor].sum().reset_index()
    receita_mensal['Ano'] = receita_mensal['Data'].dt.year
    receita_mensal['Mês'] = receita_mensal['Data'].dt.month_name()


    fig_receita_mensal = px.line(receita_mensal,
                                x = 'Mês',
                                y = coluna_valor,
                                markers=True,
                                range_y = (0, receita_mensal.max()),
                                color = 'Ano',
                                line_dash = 'Ano',
                                title='Receita Mensal ')

    fig_receita_mensal.update_layout(yaxis_title = 'Receita (R$)')


    st.plotly_chart(fig_receita_mensal, user_container_width=True)

    # Receita total por categoria
    receita_por_categoria = (
        dados.groupby('Categoria')[coluna_valor]
        .sum()
        .reset_index()
        .sort_values(by=coluna_valor, ascending=False)
    )

    # Exibir
    st.write("Receita por Categoria:")
    st.dataframe(receita_por_categoria)


    # receita por categoria
    receita_categorias = dados.groupby('Categoria')[[coluna_valor]].sum().sort_values(coluna_valor, ascending=False)

    fig_receita_categorias = px.bar( receita_categorias,
                                    text_auto=True, 
                                    title = 'Receita por categoria')

    fig_receita_categorias.update_layout(yaxis_title = 'Receita')

    st.plotly_chart(fig_receita_categorias)






   
    import plotly.express as px

    # Agrupar por mês e categoria
    receita_mensal_categoria = (
        dados.groupby([pd.Grouper(key='Data', freq='ME'), 'Categoria'])[coluna_valor]
        .sum()
        .reset_index()
    )

    # Criar colunas auxiliares de ano e mês
    receita_mensal_categoria['Ano'] = receita_mensal_categoria['Data'].dt.year
    receita_mensal_categoria['Mês'] = receita_mensal_categoria['Data'].dt.strftime('%b/%Y')  # Ex: Jan/2024

    # Ordenar por data
    receita_mensal_categoria = receita_mensal_categoria.sort_values('Data')

    # Gráfico com Plotly Express
    fig = px.bar(
        receita_mensal_categoria,
        x='Mês',
        y=coluna_valor,
        color='Categoria',
        barmode='group',  # use 'stack' para barras empilhadas
        title='Receita Mensal por Categoria',
        labels={coluna_valor: 'Receita (R$)', 'Mês': 'Mês'},
        text_auto='.2s'
    )

    fig2 = px.line(
        receita_mensal_categoria,
        x='Mês',
        y=coluna_valor,
        color='Categoria',
        markers=True,
        title='Receita Mensal por Categoria',
        labels={coluna_valor: 'Receita (R$)', 'Mês': 'Mês'},
    )


    # Exibir no Streamlit
    st.plotly_chart(fig, use_container_width=True)
    st.plotly_chart(fig2, use_container_width=True)




    # Agrupar por mês e categoria - tabela
    receita_mensal_categoria = (
        dados.groupby([pd.Grouper(key='Data', freq='ME'), 'Categoria'])[coluna_valor]
        .sum()
        .reset_index()
    )

    # Criar colunas de Ano e Mês
    receita_mensal_categoria['Ano'] = receita_mensal_categoria['Data'].dt.year
    receita_mensal_categoria['Mês'] = receita_mensal_categoria['Data'].dt.strftime('%b/%Y')

    # Ordenar por data
    receita_mensal_categoria = receita_mensal_categoria.sort_values('Data')

    # Exibir tabela no Streamlit
    st.write("Tabela Receita Mensal por Categoria:")
    st.dataframe(receita_mensal_categoria)


with aba3:
    # Regressão linear 

    import numpy as np
    from sklearn.linear_model import LinearRegression
    import plotly.express as px


    # Agrupar por mês e categoria
    receita_mensal_categoria = (
        dados.groupby([pd.Grouper(key='Data', freq='ME'), 'Categoria'])[coluna_valor]
        .sum()
        .reset_index()
    )

    # Ordenar por data
    receita_mensal_categoria = receita_mensal_categoria.sort_values('Data')

    # Criar coluna numérica para regressão (0, 1, 2,...)
    receita_mensal_categoria['Tempo'] = receita_mensal_categoria.groupby('Categoria').cumcount()



    # Armazenar previsões
    receita_mensal_categoria['Predicao'] = np.nan

    # Iterar por categoria
    for cat in receita_mensal_categoria['Categoria'].unique():
        df_cat = receita_mensal_categoria[receita_mensal_categoria['Categoria'] == cat]
        
        X = df_cat['Tempo'].values.reshape(-1,1)
        y = df_cat[coluna_valor].values
        
        modelo = LinearRegression()
        modelo.fit(X, y)
        
        # Previsão
        receita_mensal_categoria.loc[df_cat.index, 'Predicao'] = modelo.predict(X)


    fig = px.line(
        receita_mensal_categoria,
        x='Data',
        y=coluna_valor,
        color='Categoria',
        title='Receita Mensal por Categoria com Regressão Linear'
    )

    # Adicionar linha de regressão
    for cat in receita_mensal_categoria['Categoria'].unique():
        df_cat = receita_mensal_categoria[receita_mensal_categoria['Categoria'] == cat]
        fig.add_scatter(
            x=df_cat['Data'],
            y=df_cat['Predicao'],
            mode='lines',
            name=f'{cat} - Tendência',
            line=dict(dash='dash')
        )

    st.plotly_chart(fig, use_container_width=True)



    # previsão detalhada da regressão linear por categoria
    import pandas as pd
    import numpy as np
    from sklearn.linear_model import LinearRegression
    import streamlit as st

    # Agrupar por mês e categoria
    receita_mensal_categoria = (
        dados.groupby([pd.Grouper(key='Data', freq='ME'), 'Categoria'])[coluna_valor]
        .sum()
        .reset_index()
    )

    # Ordenar por data
    receita_mensal_categoria = receita_mensal_categoria.sort_values('Data')

    # Criar coluna numérica para regressão
    receita_mensal_categoria['Tempo'] = receita_mensal_categoria.groupby('Categoria').cumcount()

    # Lista para armazenar resultados
    resultados_list = []

    # Iterar por categoria e calcular regressão
    for cat in receita_mensal_categoria['Categoria'].unique():
        df_cat = receita_mensal_categoria[receita_mensal_categoria['Categoria'] == cat]
        
        X = df_cat['Tempo'].values.reshape(-1,1)
        y = df_cat[coluna_valor].values
        
        modelo = LinearRegression()
        modelo.fit(X, y)
        
        # Previsão
        receita_mensal_categoria.loc[df_cat.index, 'Predicao'] = modelo.predict(X)
        
        # Armazenar resultados em lista
        resultados_list.append({
            'Categoria': cat,
            'Slope': modelo.coef_[0],
            'Intercept': modelo.intercept_,
            'Inicio': y[0],
            'Previsao_Final': modelo.predict([[X[-1][0]]])[0]
        })

    # Converter lista em DataFrame
    resultados_regressao = pd.DataFrame(resultados_list)

    # Exibir tabela de regressão no Streamlit
    st.write("Resultados da Regressão Linear por Categoria:")
    st.dataframe(resultados_regressao)





with aba4:
    
    # Análise de Estoque
    coluna_valor_estoque = ' Preco Correto '
    # Converte a coluna para numérica (substituindo vírgula por ponto)
    dados_estoque[coluna_valor_estoque] = (
        dados_estoque[coluna_valor_estoque]
        .astype(str)          # garante que tudo é string
        .str.replace(",", ".", regex=False)  # troca vírgula por ponto
        .astype(float)        # converte para número real
    )


    # Receita total por categoria
    receita_por_categoria = (
        dados_estoque.groupby('Categoria')[coluna_valor_estoque]
        .sum()
        .reset_index()
        .sort_values(by=coluna_valor_estoque, ascending=False)
    )

    # Exibir
    st.write("Estoque por Categoria:")
    st.dataframe(receita_por_categoria)


    # receita por categoria
    receita_categorias = dados_estoque.groupby('Categoria')[[coluna_valor_estoque]].sum().sort_values(coluna_valor_estoque, ascending=False)

    fig_receita_categorias = px.bar(receita_categorias,
                                    text_auto=True, 
                                    title = 'Estoque por categoria')

    fig_receita_categorias.update_layout(yaxis_title = 'Valor (R$)')

    st.plotly_chart(fig_receita_categorias)




with aba5:
    # Confroto entre vendas/regressão e estoque atual

    st.write("Análise comparativa entre vendas e estoque atual:")

    dados_resultado = pd.read_csv(caminho_resultado, sep=None, engine="python")
    # st.dataframe(dados_resultado.head()) 

    st.dataframe(dados_resultado)


    st.write("Dianta da análise dos dados com uso de regressão linear, pode-se observar que algumas categorias apresentam uma discrepância significativa entre as vendas previstas e o estoque atual. Isso pode indicar a necessidade de ajustes no planejamento de estoque para evitar falta ou excesso de produtos. Recomenda-se uma revisão detalhada das categorias com maiores diferenças para otimizar a gestão de inventário.")
