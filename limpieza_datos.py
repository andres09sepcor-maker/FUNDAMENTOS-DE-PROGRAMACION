import pandas as pd
import streamlit as st

st.title("Limpieza de Datos")
st.write("Esta aplicación permite limpiar y procesar datos.") 

ruta = "https://github.com/andres09sepcor-maker/Salud-mental-en-adolescentes/raw/refs/heads/main/Teen_Mental_Health_Dataset.csv"
df = pd.read_csv(ruta) 
st.write(df)

st.subheader("1. Columnas del dataset")
st.write(df.columns) 

st.subheader("2. Valores nulos por columna") 
nulos = df.isnull().sum().reset_index() 
nulos.columns = ["Columna", "Valores Nulos"] 
st.write(nulos) 

st.subheader("3. Dimensiones del dataset") 
filas, columnas = df.shape 
c1, c2 = st.columns(2)
c1.metric("Filas", filas)
c2.metric("Columnas", columnas) 

#Cambiar las columnas a minusculas y sin esacios 
df.columns= df.columns.str.strip().str.lower().str.replace(" ", "_") 

#Cambiar el nombre de la columna en particular 
df.rename(columns={"columna1": "nueva_columna1"}, inplace=True) 

st.subheader("4. Columnas del dataset después de una limpieza") 
st.write(df.columns)  

#Eliminar filas y columnas completamente nulas
df.dropna(axis=0, how="all", inplace=True)#fila = 0 
df.dropna(axis=1, how="all", inplace=True)#columna = 1 
 
st.subheader("5. Dimensiones del dataset nuevas") 
filas, columnas = df.shape
c1, c2 = st.columns(2)
c1.metric("Filas", filas)
c2.metric("Columnas", columnas)

#Eliminar una columna especifica
df.drop(columns=["nombre_columna"], inplace=True) 

st.subheader("6. Dataset limpieza parcial") 
st.write(df)