import streamlit as st
import pandas as pd
import plotly.express as px

# 1. CONFIGURACIÓN DE LA PÁGINA
st.set_page_config(
    page_title="Madrid Transparencia | Publicidad Institucional",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. ESTILO DARK CUSTOM Y MÉTRICAS
st.markdown("""
    <style>
    .stApp { background-color: #0E1117; color: white; }
    [data-testid="stMetricValue"] { font-size: 1.8rem; color: #00d4ff; }
    [data-testid="stMetricLabel"] { color: #808495; }
    hr { border: 0; border-top: 1px solid #30363d; margin: 1em 0; }
    .streamlit-expanderHeader { background-color: #161b22 !important; border-color: #30363d !important; }
    </style>
    """, unsafe_allow_html=True)

# 3. CARGA Y NORMALIZACIÓN DE DATOS
@st.cache_data(show_spinner="Analizando registros municipales...")
def load_data():
    # Intentamos cargar el archivo normalizado que creamos
    try:
        df = pd.read_csv('Ayuntamiento_Madrid_publicidad_2020_2025.csv', sep=';', decimal=',')
        
        # Asegurar tipos numéricos y rellenar nulos
        df['Año'] = pd.to_numeric(df['Año'], errors='coerce').fillna(0).astype(int)
        df['IMPORTE SIN IVA'] = pd.to_numeric(df['IMPORTE SIN IVA'], errors='coerce').fillna(0)
        df['IMPORTE CON IVA'] = pd.to_numeric(df['IMPORTE CON IVA'], errors='coerce').fillna(0)
        
        # Normalizar textos para evitar errores de comparación
        for col in ['MEDIO', 'Cabecera']:
            df[col] = df[col].astype(str).str.strip().replace(['nan', 'None', ''], 'Sin especificar')
            
        return df
    except Exception as e:
        st.error(f"Error crítico al cargar el CSV: {e}")
        return None

df_raw = load_data()

# 4. FUNCIONES DE AYUDA (Formato Moneda y Gráficos)
def fmt_eur(val):
    """Formatea números al estándar español: 1.234,56 €"""
    return f"{val:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") + " €"

def build_bar_chart(data, x, y, title, orientation='h'):
    fig = px.bar(
        data, x=x, y=y, orientation=orientation,
        template="plotly_dark",
        text=data[x if orientation=='h' else y].apply(fmt_eur)
    )
    fig.update_traces(
        marker_color='#1f77b4',
        textposition='outside',
        cliponaxis=False
    )
    fig.update_layout(
        xaxis_title="", yaxis_title="",
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color="white"),
        margin=dict(l=10, r=10, t=30, b=10)
    )
    return fig

# 5. LÓGICA DE FILTROS (Sidebar)
if df_raw is not None:
    st.sidebar.title("🔍 Filtros")
    
    sel_year = st.sidebar.selectbox("Año de ejercicio", ["Todos"] + sorted(df_raw['Año'].unique().tolist(), reverse=True))
    sel_medium = st.sidebar.selectbox("Tipo de Medio", ["Todos"] + sorted(df_raw['MEDIO'].unique().tolist()))
    sel_outlet = st.sidebar.selectbox("Cabecera / Soporte", ["Todos"] + sorted(df_raw['Cabecera'].unique().tolist()))

    # Aplicar filtros
    df = df_raw.copy()
    if sel_year != "Todos": df = df[df['Año'] == sel_year]
    if sel_medium != "Todos": df = df[df['MEDIO'] == sel_medium]
    if sel_outlet != "Todos": df = df[df['Cabecera'] == sel_outlet]

    # 6. ENCABEZADO Y KPIs
    st.title("🏙️ Publicidad Institucional: Ayuntamiento de Madrid")
    st.caption("Panel de Transparencia Basado en Datos Abiertos Oficiales")
    
    kpi1, kpi2, kpi3 = st.columns(3)
    kpi1.metric("Inversión Total (Sin IVA)", fmt_eur(df['IMPORTE SIN IVA'].sum()))
    kpi2.metric("Total con Impuestos", fmt_eur(df['IMPORTE CON IVA'].sum()))
    kpi3.metric("Nº de Adjudicaciones", f"{len(df):,}".replace(",", "."))
    
    st.markdown("---")

    # 7. VISUALIZACIONES DINÁMICAS
    if sel_outlet != "Todos":
        st.subheader(f"📊 Evolución Histórica: {sel_outlet}")
        evo = df.groupby('Año')['IMPORTE SIN IVA'].sum().reset_index()
        st.plotly_chart(build_bar_chart(evo, 'Año', 'IMPORTE SIN IVA', "", 'v'), use_container_width=True)

    elif sel_medium != "Todos":
        col1, col2 = st.columns([2, 1])
        with col1:
            st.subheader(f"🏆 Top Cabeceras en {sel_medium}")
            top_m = df.groupby('Cabecera')['IMPORTE SIN IVA'].sum().nlargest(15).reset_index()
            st.plotly_chart(build_bar_chart(top_m, 'IMPORTE SIN IVA', 'Cabecera', ""), use_container_width=True)
        with col2:
            st.subheader("📅 Inversión por Año")
            evo_m = df.groupby('Año')['IMPORTE SIN IVA'].sum().reset_index()
            st.plotly_chart(build_bar_chart(evo_m, 'Año', 'IMPORTE SIN IVA', "", 'v'), use_container_width=True)

    else:
        # Vista Global
        st.subheader("📅 Gasto Total por Año (Todos los medios)")
        evo_g = df.groupby('Año')['IMPORTE SIN IVA'].sum().reset_index()
        st.plotly_chart(build_bar_chart(evo_g, 'Año', 'IMPORTE SIN IVA', "", 'v'), use_container_width=True)

        st.markdown("### 📊 Desglose por Medios (Top 10 Cabeceras)")
        for m in [med for med in df['MEDIO'].unique() if med != 'Sin especificar']:
            with st.expander(f"VER DETALLE: {m}", expanded=False):
                data_m = df[df['MEDIO'] == m].groupby('Cabecera')['IMPORTE SIN IVA'].sum().nlargest(10).reset_index()
                if not data_m.empty:
                    st.plotly_chart(build_bar_chart(data_m, 'IMPORTE SIN IVA', 'Cabecera', ""), use_container_width=True)

    # 8. PIE DE PÁGINA Y DESCARGO LEGAL
    st.markdown("---")
    l_col, r_col = st.columns([2, 1])
    with l_col:
        st.markdown("""
        **Aviso de Transparencia:** Esta visualización procesa datos públicos con fines informativos. 
        Los importes pueden variar respecto a las liquidaciones finales debido a procesos de redondeo o 
        correcciones en la fuente original. No constituye un documento oficial.
        """)
    with r_col:
        st.markdown("**Enlaces de Interés**")
        st.markdown("🔗 [Portal de Transparencia](https://transparencia.madrid.es/portal/site/transparencia)")
        st.markdown("📥 [Descargar Datos Originales](https://datos.madrid.es)")

    # Botón de descarga de la vista actual
    csv_data = df.to_csv(index=False, sep=';', decimal=',').encode('utf-8')
    st.sidebar.download_button(
        label="📥 Descargar Selección (CSV)",
        data=csv_data,
        file_name='madrid_transparencia_filtrado.csv',
        mime='text/csv'
    )
else:
    st.error("Archivo de datos no encontrado.")