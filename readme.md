# 📊 Dashboard de Transparencia: Publicidad Institucional (Madrid 2020-2025)

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.25+-FF4B4B.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

Esta aplicación interactiva permite analizar de forma visual y sencilla la inversión en publicidad institucional del **Ayuntamiento de Madrid** durante el periodo 2020-2025. El proyecto nace con el objetivo de democratizar el acceso a los datos de transparencia, permitiendo a cualquier ciudadano entender dónde se invierten los recursos públicos en medios de comunicación.

## 🚀 Funcionalidades

- **Métricas en Tiempo Real:** Visualización instantánea de inversión total (Sin IVA y Con IVA) y volumen de contratos según los filtros.
- **Filtrado Avanzado:** - Por **Año** de ejercicio.
    - Por **Medio** (Internet, Radio, Prensa, Televisión, Exterior, Cine).
    - Por **Cabecera o Soporte** específico (ej. "El País", "SER", "Facebook").
- **Visualizaciones Optimizadas:** - Gráficos de barras con formato moneda española (€).
    - Desglose detallado por categorías de medios mediante paneles expandibles.
    - Interfaz en Modo Oscuro (Dark Mode) para una mejor experiencia visual.
- **Exportación:** Botón de descarga directa de la base de datos filtrada en formato CSV.

## 📂 Estructura del Repositorio

```text
├── app.py              # Código fuente de la aplicación Streamlit
├── requirements.txt    # Librerías necesarias para el despliegue (pandas, plotly, streamlit)
├── Ayuntamiento_Madrid_publicidad_2020_2025.csv  # Dataset normalizado
└── README.md           # Documentación del proyecto
🛠️ Instalación y Uso Local
Si deseas ejecutar el dashboard en tu propio equipo, sigue estos pasos:

Clonar el repositorio:

Bash
git clone [https://github.com/tu-usuario/madrid-transparencia-publicidad.git](https://github.com/tu-usuario/madrid-transparencia-publicidad.git)
cd madrid-transparencia-publicidad
Instalar dependencias:

Bash
pip install -r requirements.txt
Lanzar la aplicación:

Bash
streamlit run app.py
⚖️ Aviso Legal y Fuente de los Datos
Los datos analizados en esta plataforma son de carácter público y han sido obtenidos del Portal de Transparencia del Ayuntamiento de Madrid.

Fuente: transparencia.madrid.es

Procesamiento: Se ha realizado una limpieza técnica para unificar nombres de cabeceras y corregir formatos numéricos, asegurando la integridad de las gráficas.

Este panel es una iniciativa independiente y no representa una comunicación oficial del Ayuntamiento de Madrid.

Desarrollado con fines de transparencia y análisis de datos.