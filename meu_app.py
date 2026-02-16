# IMPORTANDO A LIB STREAMLIT

import streamlit as st
import pandas as pd

# configurando a página
st.set_page_config(page_title="Meu Site Streamlit")

#colocando um texto
#st.write("Meu primeiro site com Streamlit")
#CRIAR AS SEÇÕES DO SITE POR CONTAINERS


with st.container():
    #adicionando um título e subtítulo
    st.subheader("Meu primeiro site com o Streamlit")
    st.title("Dashboard de Contratos")
    st.write("Informações sobre os contratos fechados pela Hash&Co ao longo de maio")
#adicionando um link
    st.write("Quer aprender Python? [Clique aqui](https://www.hashtagtreinamentos.com/)")

# Carregando os dados no site

# with st.container():
#    st.write("---")
#    dados = pd.read_csv("resultados.csv")
#    st.area_chart(dados, x="Data", y="Contratos")


# Criando uma função para carregar os dados
# Essa forma é muito melhor do que carregar os dados de forma direta como mostrado acima
# Isso vai renderizar muito mais rápido para o usuário

# >>> Decorator: vai adicionar uma funcionalidade à função criada abaixo
# Isso armazena no cache do navegador do usuário, isso vai ajudar nas próximas vezes que o usuário for acessar
# vai já carregar o que está no cache, isso deixa mais performático
@st.cache_data

# Criando a função
def carregar_dados():
    tabela = pd.read_csv("resultados.csv")
    return tabela

# Usando a função num container
with st.container():
    st.write("---")
# Deixando o gráfico mais interativo com botões
    #menu dropdown
    qtde_dias = st.selectbox("Selecione o período", ["7D", "15D", "21D", "30D"]) 
    #transformando o texto acima num número
    num_dias = int(qtde_dias.replace("D", "")) 
    dados = carregar_dados()
    #Aqui estamos pegando do item mais recente até o mais antigo, deixando o índice negativo, pois estamos pecorrendo uma lista
    dados = dados[-num_dias:] 
    st.area_chart(dados, x="Data", y="Contratos")


