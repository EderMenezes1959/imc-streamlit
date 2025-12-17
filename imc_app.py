# imc_app.py
import streamlit as st

# Função para calcular IMC
def calcular_imc(peso, altura):
    return peso / (altura ** 2)

# Função para classificar IMC
def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif 18.5 <= imc < 24.9:
        return "Peso normal"
    elif 25 <= imc < 29.9:
        return "Sobrepeso"
    elif 30 <= imc < 39.9:
        return "Obesidade"
    else:
        return "Obesidade grave"

# Título do app
st.title("🟦 Calculadora de IMC - Autor: Eder")

# Entrada de dados
peso = st.number_input("Digite seu peso (kg):", min_value=1.0, step=0.1)
altura = st.number_input("Digite sua altura (m):", min_value=0.5, step=0.01)

# Botão de cálculo
if st.button("Calcular IMC"):
    imc = calcular_imc(peso, altura)
    classificacao = classificar_imc(imc)
    
    # Cores simples para cada classificação
    if imc < 18.5:
        cor = "blue"
    elif 18.5 <= imc < 24.9:
        cor = "green"
    elif 25 <= imc < 29.9:
        cor = "orange"
    else:
        cor = "red"
    
    # Exibir resultado
    st.markdown(f"**Seu IMC:** <span style='color:{cor}'>{imc:.2f}</span>", unsafe_allow_html=True)
    st.markdown(f"**Classificação:** <span style='color:{cor}'>{classificacao}</span>", unsafe_allow_html=True)
