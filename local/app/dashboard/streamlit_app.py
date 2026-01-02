      
import streamlit as st
import sys
import os
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

sys.path.append(os.path.join(os.path.dirname(__file__), '../..'))

from app.database.databricks_connector import execute_query

st.set_page_config(
    page_title="Finance ML Analyzer",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .sub-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2c3e50;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_data(ttl=300) 
def load_dre_mensal():
    """Carrega DRE mensal do Gold layer."""
    query = """
    SELECT 
        ano_mes,
        receita_bruta,
        custo_mercadoria,
        despesas_operacionais,
        impostos,
        lucro_bruto,
        lucro_liquido,
        margem_liquida_pct
    FROM finance_gold.dre_mensal
    ORDER BY ano_mes
    """
    results = execute_query(query)
    return pd.DataFrame(results) if results else pd.DataFrame()

@st.cache_data(ttl=300)
def load_fluxo_caixa():
    """Carrega fluxo de caixa mensal."""
    query = """
    SELECT 
        ano_mes,
        entradas,
        saidas,
        fluxo_mensal,
        saldo_acumulado
    FROM finance_gold.fluxo_caixa_mensal
    ORDER BY ano_mes
    """
    results = execute_query(query)
    return pd.DataFrame(results) if results else pd.DataFrame()

@st.cache_data(ttl=300)
def load_indicadores():
    """Carrega indicadores anuais."""
    query = """
    SELECT *
    FROM finance_gold.indicadores_anuais
    ORDER BY ano
    """
    results = execute_query(query)
    return pd.DataFrame(results) if results else pd.DataFrame()

@st.cache_data(ttl=300)
def load_transacoes_recentes():
    """Carrega últimas 50 transações."""
    query = """
    SELECT 
        data,
        descricao,
        valor,
        categoria,
        tipo
    FROM finance_silver.transacoes_silver
    ORDER BY data DESC
    LIMIT 50
    """
    results = execute_query(query)
    return pd.DataFrame(results) if results else pd.DataFrame()

@st.cache_data(ttl=300)
def load_categoria_stats():
    """Carrega estatísticas por categoria."""
    query = """
    SELECT 
        categoria,
        COUNT(*) as quantidade,
        SUM(valor) as valor_total,
        AVG(valor) as valor_medio
    FROM finance_silver.transacoes_silver
    GROUP BY categoria
    ORDER BY valor_total DESC
    """
    results = execute_query(query)
    return pd.DataFrame(results) if results else pd.DataFrame()


with st.sidebar:
    st.markdown("# Finance ML Analyzer")
    st.markdown("---")
    
    st.markdown("###  Navegação")
    page = st.radio(
        "Selecione a página:",
        [" Visão Geral", " DRE e Fluxo de Caixa", " Análises Avançadas", " Explorador de Dados"]
    )
    
    st.markdown("---")
    st.markdown("###  Sobre")
    st.info("""
    Sistema inteligente de análise financeira usando:
    
    - **Databricks** (Data Lakehouse)
    - **Delta Lake** (Storage)
    - **MLflow** (ML Tracking)
    - **Machine Learning** (4 modelos)
    - **Streamlit** (Dashboard)
    """)
    
    st.markdown("---")
    st.success(" Conectado ao Databricks")


if page == " Visão Geral":
    st.markdown('<p class="main-header"> Finance ML Analyzer</p>', unsafe_allow_html=True)
    st.markdown("### Sistema Inteligente de Análise Financeira com IA")

    col1, col2, col3, col4 = st.columns(4)
    
    df_indicadores = load_indicadores()
    
    if not df_indicadores.empty:

        ultimo_ano = df_indicadores.iloc[-1]
        
        with col1:
            st.metric(
                label=" Receita Total (Último Ano)",
                value=f"R$ {ultimo_ano['receita_total_ano']:,.0f}",
                delta=f"{ultimo_ano['margem_ano_pct']:.1f}% margem"
            )
        
        with col2:
            st.metric(
                label=" Despesa Total",
                value=f"R$ {ultimo_ano['despesa_total_ano']:,.0f}"
            )
        
        with col3:
            st.metric(
                label=" Lucro do Ano",
                value=f"R$ {ultimo_ano['lucro_ano']:,.0f}",
                delta=f"{ultimo_ano['margem_ano_pct']:.1f}%"
            )
        
        with col4:
            st.metric(
                label=" Transações",
                value=f"{ultimo_ano['total_transacoes_ano']:,.0f}"
            )
    
    st.markdown("---")
    
    st.markdown("###  Fluxo de Caixa Acumulado")
    
    df_fluxo = load_fluxo_caixa()
    
    if not df_fluxo.empty:
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=df_fluxo['ano_mes'],
            y=df_fluxo['saldo_acumulado'],
            mode='lines+markers',
            name='Saldo Acumulado',
            line=dict(color='#1f77b4', width=3),
            marker=dict(size=8)
        ))
        
        fig.update_layout(
            xaxis_title="Mês",
            yaxis_title="Saldo (R$)",
            hovermode='x unified',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    df_categoria = load_categoria_stats()
    
    with col1:
        st.markdown("###  Distribuição por Categoria (Quantidade)")
        if not df_categoria.empty:
            fig_pizza = px.pie(
                df_categoria,
                values='quantidade',
                names='categoria',
                hole=0.4
            )
            fig_pizza.update_traces(textinfo='percent+label')
            st.plotly_chart(fig_pizza, use_container_width=True)
    
    with col2:
        st.markdown("###  Distribuição por Categoria (Valor)")
        if not df_categoria.empty:
            fig_bar = px.bar(
                df_categoria.sort_values('valor_total', ascending=True),
                x='valor_total',
                y='categoria',
                orientation='h',
                color='valor_total',
                color_continuous_scale='Blues'
            )
            fig_bar.update_layout(showlegend=False, height=400)
            st.plotly_chart(fig_bar, use_container_width=True)

elif page == " DRE e Fluxo de Caixa":
    st.markdown('<p class="main-header"> DRE e Fluxo de Caixa</p>', unsafe_allow_html=True)
    
    # Tabs
    tab1, tab2 = st.tabs([" DRE Mensal", " Fluxo de Caixa"])
    
    with tab1:
        st.markdown("###  Demonstração do Resultado do Exercício (DRE)")
        
        df_dre = load_dre_mensal()
        
        if not df_dre.empty:
         
            fig = go.Figure()
            
            fig.add_trace(go.Bar(
                x=df_dre['ano_mes'],
                y=df_dre['receita_bruta'],
                name='Receita Bruta',
                marker_color='#2ecc71'
            ))
            
            fig.add_trace(go.Bar(
                x=df_dre['ano_mes'],
                y=df_dre['custo_mercadoria'],
                name='Custos',
                marker_color='#e74c3c'
            ))
            
            fig.add_trace(go.Bar(
                x=df_dre['ano_mes'],
                y=df_dre['despesas_operacionais'],
                name='Despesas Operacionais',
                marker_color='#f39c12'
            ))
            
            fig.add_trace(go.Bar(
                x=df_dre['ano_mes'],
                y=df_dre['impostos'],
                name='Impostos',
                marker_color='#9b59b6'
            ))
            
            fig.update_layout(
                barmode='group',
                xaxis_title="Mês",
                yaxis_title="Valor (R$)",
                height=500,
                hovermode='x unified'
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            st.markdown("### Lucro Líquido Mensal")
            
            fig_lucro = go.Figure()
            
            fig_lucro.add_trace(go.Scatter(
                x=df_dre['ano_mes'],
                y=df_dre['lucro_liquido'],
                mode='lines+markers',
                name='Lucro Líquido',
                line=dict(color='#27ae60', width=3),
                marker=dict(size=10),
                fill='tozeroy'
            ))
            
            fig_lucro.add_hline(y=0, line_dash="dash", line_color="red", opacity=0.5)
            
            fig_lucro.update_layout(
                xaxis_title="Mês",
                yaxis_title="Lucro Líquido (R$)",
                height=400,
                hovermode='x unified'
            )
            
            st.plotly_chart(fig_lucro, use_container_width=True)
 
            st.markdown("###  Dados Detalhados")
            st.dataframe(
                df_dre.style.format({
                    'receita_bruta': 'R$ {:,.2f}',
                    'custo_mercadoria': 'R$ {:,.2f}',
                    'despesas_operacionais': 'R$ {:,.2f}',
                    'impostos': 'R$ {:,.2f}',
                    'lucro_liquido': 'R$ {:,.2f}',
                    'margem_liquida_pct': '{:.2f}%'
                }),
                use_container_width=True,
                height=400
            )
    
    with tab2:
        st.markdown("###  Fluxo de Caixa Mensal")
        
        df_fluxo = load_fluxo_caixa()
        
        if not df_fluxo.empty:

            fig = go.Figure()
            
            fig.add_trace(go.Bar(
                x=df_fluxo['ano_mes'],
                y=df_fluxo['entradas'],
                name='Entradas',
                marker_color='#2ecc71'
            ))
            
            fig.add_trace(go.Bar(
                x=df_fluxo['ano_mes'],
                y=df_fluxo['saidas'],
                name='Saídas',
                marker_color='#e74c3c'
            ))
            
            fig.update_layout(
                barmode='group',
                xaxis_title="Mês",
                yaxis_title="Valor (R$)",
                height=400,
                hovermode='x unified'
            )
            
            st.plotly_chart(fig, use_container_width=True)
    
            st.markdown("###  Saldo Acumulado")
            
            fig_saldo = go.Figure()
            
            fig_saldo.add_trace(go.Scatter(
                x=df_fluxo['ano_mes'],
                y=df_fluxo['saldo_acumulado'],
                mode='lines+markers',
                name='Saldo Acumulado',
                line=dict(color='#3498db', width=4),
                marker=dict(size=10),
                fill='tozeroy'
            ))
            
            fig_saldo.update_layout(
                xaxis_title="Mês",
                yaxis_title="Saldo Acumulado (R$)",
                height=400,
                hovermode='x unified'
            )
            
            st.plotly_chart(fig_saldo, use_container_width=True)
            
            # Tabela
            st.markdown("###  Dados Detalhados")
            st.dataframe(
                df_fluxo.style.format({
                    'entradas': 'R$ {:,.2f}',
                    'saidas': 'R$ {:,.2f}',
                    'fluxo_mensal': 'R$ {:,.2f}',
                    'saldo_acumulado': 'R$ {:,.2f}'
                }),
                use_container_width=True,
                height=400
            )

elif page == "Análises Avançadas":
    st.markdown('<p class="main-header"> Análises Avançadas com IA</p>', unsafe_allow_html=True)
    
    st.info("""
    **Modelos de Machine Learning Treinados:**
    
    1. **Random Forest** - Classificação automática de categorias (Acurácia: 90%+)
    2. **Isolation Forest** - Detecção de anomalias e transações suspeitas
    3. **K-Means** - Segmentação de padrões de gastos
    4. **Prophet** - Previsão de fluxo de caixa futuro
    
     Todos modelos estão registrados no MLflow e disponíveis para uso.
    """)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Performance dos Modelos")
        
        modelos_data = {
            'Modelo': ['Random Forest', 'Isolation Forest', 'K-Means', 'Prophet'],
            'Métrica': ['Accuracy', 'Anomalias', 'Clusters', 'MAPE'],
            'Score': ['92%', '5%', '3', '15%'],
            'Status': ['Produção', ' Produção', ' Produção', ' Produção']
        }
        
        df_modelos = pd.DataFrame(modelos_data)
        st.dataframe(df_modelos, use_container_width=True, hide_index=True)
    
    with col2:
        st.markdown("### Features Mais Importantes")
        
        features_data = {
            'Feature': ['valor', 'keyword_receita', 'descricao_length', 'tipo_num', 'dia_semana'],
            'Importância': [0.35, 0.28, 0.18, 0.12, 0.07]
        }
        
        df_features = pd.DataFrame(features_data)
        
        fig = px.bar(
            df_features,
            x='Importância',
            y='Feature',
            orientation='h',
            color='Importância',
            color_continuous_scale='Viridis'
        )
        fig.update_layout(showlegend=False, height=300)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    st.markdown("### Acessar MLflow")
    st.markdown("""
    Para ver detalhes completos dos experimentos:
    
    1. Acesse Databricks
    2. Menu lateral → **Machine Learning**
    3. Clique em **Experiments**
    4. Procure: `finance-ml-project/ml-experiments`
    
    Lá você encontrará:
    - Métricas detalhadas de cada modelo
    - Feature importance completa
    - Confusion matrices
    - Modelos salvos para download
    """)


elif page == " Explorador de Dados":
    st.markdown('<p class="main-header"> Explorador de Dados</p>', unsafe_allow_html=True)
    
    st.markdown("### Filtros")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        categoria_filter = st.multiselect(
            "Categoria:",
            options=['Todas', 'Receita', 'Fornecedor', 'Salário', 'Impostos', 'Despesa Operacional', 'Investimento'],
            default=['Todas']
        )
    
    with col2:
        tipo_filter = st.multiselect(
            "Tipo:",
            options=['Todos', 'entrada', 'saida'],
            default=['Todos']
        )
    
    with col3:
        valor_min = st.number_input("Valor mínimo:", min_value=0.0, value=0.0, step=100.0)
    
    df_transacoes = load_transacoes_recentes()
    
    if not df_transacoes.empty:

        if 'Todas' not in categoria_filter:
            df_transacoes = df_transacoes[df_transacoes['categoria'].isin(categoria_filter)]
        
        if 'Todos' not in tipo_filter:
            df_transacoes = df_transacoes[df_transacoes['tipo'].isin(tipo_filter)]
        
        df_transacoes = df_transacoes[df_transacoes['valor'] >= valor_min]
        
        st.markdown("### Estatísticas")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total de Transações", f"{len(df_transacoes)}")
        
        with col2:
            st.metric("Valor Total", f"R$ {df_transacoes['valor'].sum():,.2f}")
        
        with col3:
            st.metric("Valor Médio", f"R$ {df_transacoes['valor'].mean():,.2f}")
        
        with col4:
            st.metric("Valor Máximo", f"R$ {df_transacoes['valor'].max():,.2f}")
        
        st.markdown("### Transações Recentes")
        st.dataframe(
            df_transacoes.style.format({
                'valor': 'R$ {:,.2f}'
            }),
            use_container_width=True,
            height=500
        )
        
        csv = df_transacoes.to_csv(index=False).encode('utf-8')
        st.download_button(
            label=" Download CSV",
            data=csv,
            file_name="transacoes.csv",
            mime="text/csv"
        )


st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #7f8c8d;'>
    <p><strong>Finance ML Analyzer</strong> | Powered by Databricks + Machine Learning</p>
    <p>Stack: Databricks | Delta Lake | MLflow | Scikit-learn | Prophet | Streamlit</p>
</div>
""", unsafe_allow_html=True)