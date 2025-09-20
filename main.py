import pandas as pd
import streamlit as st
import plotly.express as px

#injetando css
st.markdown("""
<style>
#dashboard-de-analise-de-roupas {
     color: #b209f5ff       
}

</style>
""", unsafe_allow_html=True)




# configuraçao da pagina
st.set_page_config(
    page_title="dashboard da zara",
    layout="wide"
)

st.title("dashboard de analise de roupas")
st.markdown("**explore** os dados de produtos da zara")

@st.cache_data
def load_data():
    df = pd.read_csv("zara.csv", sep=";")
    return df

df = load_data()

section = st.sidebar.multiselect(
    "selecione a seçao: ",
    options=df['section'].unique(),
    default=df['section'].unique()
)

promotion = st.sidebar.multiselect(
    "selecione se quer itens promocionais: ",
    options=df['Promotion'].unique(),
    default=df['Promotion'].unique()
)
df_filtered = df[df["section"].isin(section) &
              df["Promotion"].isin(promotion)
] 
                          

st.subheader("principais metricas: ")
col1, col2, col3 = st.columns(3)
col1.metric("total de produtos", len(df_filtered))
col2.metric("soma entre os produtos totais", round (df_filtered['price'].sum(), 2))
col3.metric("media de preços", round (df_filtered['price'].mean(), 2))


price_distribution = px.histogram(
    df_filtered,
    x="price",
    nbins=50,
    title="distribuiçao de preços",
    template="plotly_white"
)
st.plotly_chart(price_distribution)
st.dataframe(df_filtered)
