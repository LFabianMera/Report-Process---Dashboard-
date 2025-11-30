import pandas as pd
import streamlit as st
import plotly.express as px

# =========================
# 1. CARGA DE DATOS
# =========================
@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    return df

# Cambia la ruta si tu archivo se llama distinto



# Cargar el archivo CSV directamente desde la ruta proporcionada
CSV_PATH = r"C:\Fabian\Portafolio\Pagina Web\Projects\Social media and mental health balance\Mental_Health_and_Social_Media_Balance_Dataset.csv"
try:
    df = pd.read_csv(CSV_PATH)
    st.info(f"Columnas originales en el archivo cargado: {list(df.columns)}")
except Exception as e:
    st.error(f"No se pudo cargar el archivo CSV: {e}")
    st.stop()

# Usar los nombres originales de las columnas

# Verificar que las columnas necesarias existen
required_cols = [
    "User_ID", "Age", "Gender", "Daily_Screen_Time(hrs)", "Sleep_Quality(1-10)", "Stress_Level(1-10)",
    "Days_Without_Social_Media", "Exercise_Frequency(week)", "Social_Media_Platform", "Happiness_Index(1-10)"
]
missing_cols = [col for col in required_cols if col not in df.columns]
if missing_cols:
    st.error(f"Faltan columnas en el dataset: {', '.join(missing_cols)}")
    st.stop()

# =========================
# 2. CONFIGURACIÓN BÁSICA
# =========================
st.set_page_config(
    page_title="Mental Health & Social Media Dashboard",
    layout="wide"
)

st.title("📊 Mental Health & Social Media Balance Dashboard")
st.markdown("Análisis interactivo del dataset de salud mental y uso de redes sociales.")

# =========================
# 3. FILTROS EN SIDEBAR
# =========================
st.sidebar.header("Filtros")

# Filtro por rango de edad
min_age = int(df["Age"].min())
max_age = int(df["Age"].max())
age_range = st.sidebar.slider(
    "Rango de edad",
    min_value=min_age,
    max_value=max_age,
    value=(min_age, max_age)
)

# Filtro por género
genders = df["Gender"].unique().tolist()
selected_genders = st.sidebar.multiselect(
    "Género",
    options=genders,
    default=genders
)

# Filtro por plataforma
platforms = df["Social_Media_Platform"].unique().tolist()
selected_platforms = st.sidebar.multiselect(
    "Plataforma de redes sociales",
    options=platforms,
    default=platforms
)

# Aplicar filtros
filtered_df = df[
    (df["Age"].between(age_range[0], age_range[1])) &
    (df["Gender"].isin(selected_genders)) &
    (df["Social_Media_Platform"].isin(selected_platforms))
]

st.markdown(f"**Registros filtrados:** {len(filtered_df)} / {len(df)}")

# =========================
# 4. KPIs PRINCIPALES
# =========================
st.subheader("📌 Indicadores clave")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "⏱️ Tiempo de pantalla promedio (hrs)",
        f"{filtered_df['Daily_Screen_Time(hrs)'].mean():.2f}"
    )

with col2:
    st.metric(
        "😴 Calidad de sueño promedio (1-10)",
        f"{filtered_df['Sleep_Quality(1-10)'].mean():.2f}"
    )

with col3:
    st.metric(
        "😵 Nivel de estrés promedio (1-10)",
        f"{filtered_df['Stress_Level(1-10)'].mean():.2f}"
    )

with col4:
    st.metric(
        "😀 Índice de felicidad promedio (1-10)",
        f"{filtered_df['Happiness_Index(1-10)'].mean():.2f}"
    )

# =========================
# 5. GRÁFICOS PRINCIPALES
# =========================

st.subheader("📈 Relaciones clave")

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Tiempo en pantalla vs Felicidad",
    "Estrés vs Sueño",
    "Felicidad por plataforma",
    "Matriz de correlación",
    "Ejercicio semanal vs Felicidad",
    "Días sin redes vs Felicidad"
])

# --- TAB 1: Screen Time vs Happiness ---
with tab1:
    st.markdown("### ⏱️ Tiempo de pantalla vs 😀 Felicidad")
    fig1 = px.scatter(
        filtered_df,
        x="Daily_Screen_Time(hrs)",
        y="Happiness_Index(1-10)",
        color="Social_Media_Platform",
        hover_data=["Age", "Gender"],
        trendline="ols",
        labels={
            "Daily_Screen_Time(hrs)": "Tiempo de pantalla (hrs)",
            "Happiness_Index(1-10)": "Índice de felicidad (1-10)"
        }
    )
    st.plotly_chart(fig1, width='stretch', key='fig1')

# --- TAB 2: Stress vs Sleep ---
with tab2:
    st.markdown("### 😵 Estrés vs 😴 Calidad de sueño")
    fig2 = px.scatter(
        filtered_df,
        x="Sleep_Quality(1-10)",
        y="Stress_Level(1-10)",
        color="Social_Media_Platform",
        hover_data=["Age", "Gender"],
        trendline="ols",
        labels={
            "Sleep_Quality(1-10)": "Calidad de sueño (1-10)",
            "Stress_Level(1-10)": "Nivel de estrés (1-10)"
        }
    )
    st.plotly_chart(fig2, width='stretch', key='fig2')

# --- TAB 3: Happiness by Platform ---
with tab3:
    st.markdown("### 😀 Distribución de felicidad por plataforma")
    fig3 = px.box(
        filtered_df,
        x="Social_Media_Platform",
        y="Happiness_Index(1-10)",
        color="Social_Media_Platform",
        labels={
            "Social_Media_Platform": "Plataforma",
            "Happiness_Index(1-10)": "Índice de felicidad (1-10)"
        }
    )
    st.plotly_chart(fig3, width='stretch', key='fig3')

# --- TAB 5: Exercise Frequency vs Happiness ---
with tab5:
    st.markdown("### 🏃‍♂️ Frecuencia de ejercicio semanal vs 😀 Felicidad")
    fig5 = px.scatter(
        filtered_df,
        x="Exercise_Frequency(week)",
        y="Happiness_Index(1-10)",
        color="Social_Media_Platform",
        hover_data=["Age", "Gender"],
        trendline="ols",
        labels={
            "Exercise_Frequency(week)": "Ejercicio semanal",
            "Happiness_Index(1-10)": "Índice de felicidad (1-10)"
        }
    )
    st.plotly_chart(fig5, width='stretch', key='fig5')

# --- TAB 6: Days Without Social Media vs Happiness ---
with tab6:
    st.markdown("### 📵 Días sin redes sociales vs 😀 Felicidad")
    fig6 = px.scatter(
        filtered_df,
        x="Days_Without_Social_Media",
        y="Happiness_Index(1-10)",
        color="Social_Media_Platform",
        hover_data=["Age", "Gender"],
        trendline="ols",
        labels={
            "Days_Without_Social_Media": "Días sin redes sociales",
            "Happiness_Index(1-10)": "Índice de felicidad (1-10)"
        }
    )
    st.plotly_chart(fig6, width='stretch', key='fig6')

# --- TAB 4: Correlation Matrix ---
with tab4:
    st.markdown("### 🔗 Matriz de correlación")
    if st.button("Limpiar caché de Streamlit"):
        st.cache_data.clear()
    numeric_cols = [
        "Age",
        "Daily_Screen_Time(hrs)",
        "Sleep_Quality(1-10)",
        "Stress_Level(1-10)",
        "Days_Without_Social_Media",
        "Exercise_Frequency(week)",
        "Happiness_Index(1-10)"
    ]
    # Print columns for debugging
    st.write("Intentando calcular correlación con columnas:", numeric_cols)
    try:
        corr = filtered_df[numeric_cols].corr()
        fig4 = px.imshow(
            corr,
            text_auto=True,
            color_continuous_scale="RdBu",
            zmin=-1,
            zmax=1,
            labels=dict(color="Correlación")
        )
        st.plotly_chart(fig4, width='stretch', key='fig4')
    except KeyError as e:
        st.error(f"KeyError al calcular la matriz de correlación: {e}")

# =========================
# 6. TABLA FINAL
# =========================
st.subheader("📄 Datos filtrados")
st.dataframe(filtered_df, width='stretch')

st.caption("Dashboard generado con Streamlit + Plotly.")
