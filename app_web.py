import streamlit as st
import os
import time

# Configuracion de la pagina principal
st.set_page_config(page_title="Algoritmos 3x3", layout="wide")

# Base de datos de los casos a renderizar
casos = [
    {"nombre": "Caso 1", "img": "caso1.gif", "algo": "R U^2 R' U' R U' R'"},
    {"nombre": "Caso 2", "img": "caso2.gif", "algo": "R U R' U R U^2 R'"},
    {"nombre": "Caso 3", "img": "caso3.gif", "algo": "L F R' F' L' F R F'"},
    {"nombre": "Caso 4", "img": "caso4.gif", "algo": "R^2 D R' U^2 R D' R' U^2 R^2"},
    {"nombre": "Caso 5", "img": "caso5.gif", "algo": "L' U' L U' B U' L' U' L U B'"},
    {"nombre": "Caso 6", "img": "caso6.gif", "algo": "F (R U R' U')*3 F'"},
    {"nombre": "Caso 7", "img": "caso7.gif", "algo": "R U^2 R^2 U' R^2 U' R^2 U^2 R"},
    {"nombre": "Horario (Caso 8)", "img": "caso8.gif", "algo": "R' U R' U' R' U' R' U R U R^2"},
    {"nombre": "Anti Horario (Caso 9)", "img": "caso9.gif", "algo": "R^2 U' R' U' R U R U R U' R"},
    {"nombre": "Parejas (Caso 10)", "img": "caso10.gif", "algo": "M^2 U M^2 U M U^2 M^2 U^2 M U^2"},
    {"nombre": "Cruz (Caso 11)", "img": "caso11.gif", "algo": "M^2 U' M^2 U^2 M^2 U' M^2"}
]

# Renderizado del menu lateral
st.sidebar.title("Opciones")
menu_seleccion = st.sidebar.radio("Ir a:", ["Algoritmos 3x3", "Notaciones", "Cronometro"])

st.sidebar.markdown("---")
st.sidebar.text("Hecho por @_jotaaperices_")

if menu_seleccion == "Algoritmos 3x3":
    st.title("Casos:")
    
    # Estructura de cuadricula en 3 columnas
    columnas = st.columns(3)
    
    # Iteracion para distribuir la informacion de los casos
    for indice, caso in enumerate(casos):
        columna_actual = columnas[indice % 3]
        
        with columna_actual:
            st.write(f"**{caso['nombre']}**")
            
            # Carga condicional de imagenes para prevenir excepciones
            if os.path.exists(caso["img"]):
                st.image(caso["img"])
            else:
                st.warning(f"Imagen {caso['img']} no encontrada")
            
            # Despliegue del algoritmo correspondiente
            if st.button(f"Ver algoritmo", key=caso['nombre']):
                st.info(caso["algo"])

elif menu_seleccion == "Notaciones":
    st.title("Notaciones")
    
    # Estructura de 2 columnas para imagenes paralelas
    col1, col2 = st.columns(2)
    
    with col1:
        if os.path.exists('Notaciones.gif'):
            st.image('Notaciones.gif')
        else:
            st.warning("Imagen Notaciones.gif no encontrada")
            
    with col2:
        if os.path.exists('NotacionesPrimas.gif'):
            st.image('NotacionesPrimas.gif')
        else:
            st.warning("Imagen NotacionesPrimas.gif no encontrada")

elif menu_seleccion == "Cronometro":
    st.title("Cronometro")
    
    # Inicializacion de variables de sesion para control de estado
    if 'corriendo' not in st.session_state:
        st.session_state.corriendo = False

    # Alternador de estado del cronometro
    if st.button("Start / Stop"):
        st.session_state.corriendo = not st.session_state.corriendo
    
    # Espacio reservado para la actualizacion del tiempo
    visor_tiempo = st.empty()
    visor_tiempo.markdown("## 0:0:0")
    
    if st.session_state.corriendo:
        segundos_totales = 0
        
        # Ciclo de tiempo activo
        while st.session_state.corriendo:
            horas = segundos_totales // 3600
            minutos = (segundos_totales % 3600) // 60
            segundos = segundos_totales % 60
            
            visor_tiempo.markdown(f"## {horas}:{minutos}:{segundos}")
            time.sleep(1)
            segundos_totales += 1