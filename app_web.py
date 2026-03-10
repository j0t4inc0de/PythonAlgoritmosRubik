import streamlit as st
import os

# Configuracion inicial de la pagina web
st.set_page_config(page_title="Algoritmos 3x3", layout="wide")

# Lista de diccionarios que almacena la informacion de cada caso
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

# Construccion del menu de navegacion lateral
st.sidebar.title("Opciones")
menu_seleccion = st.sidebar.radio("Ir a:", ["Algoritmos 3x3", "Notaciones", "Cronometro"])

st.sidebar.markdown("---")
st.sidebar.text("Hecho por @_jotaaperices_")

# Renderizado de la vista principal de Algoritmos
if menu_seleccion == "Algoritmos 3x3":
    st.title("Casos:")
    
    # Se generan 3 columnas para organizar el contenido en forma de cuadricula
    columnas = st.columns(3)
    
    # Iteracion sobre la lista de casos para distribuir los elementos en las columnas
    for indice, caso in enumerate(casos):
        columna_actual = columnas[indice % 3]
        
        with columna_actual:
            st.write(f"**{caso['nombre']}**")
            
            # Validacion de existencia del archivo de imagen para prevenir errores de carga
            if os.path.exists(caso["img"]):
                st.image(caso["img"])
            else:
                st.warning(f"Imagen {caso['img']} no encontrada")
            
            # Boton interactivo para desplegar la notacion del algoritmo
            if st.button(f"Ver algoritmo", key=caso['nombre']):
                st.info(caso["algo"])

# Secciones de las otras vistas preparadas para ser desarrolladas
elif menu_seleccion == "Notaciones":
    st.title("Notaciones")
    st.write("Vista de notaciones en construccion.")

elif menu_seleccion == "Cronometro":
    st.title("Cronometro")
    st.write("Vista de cronometro en construccion.")