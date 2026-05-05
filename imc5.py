import streamlit as st

# Título
st.title("Calculadora de IMC 🧮😁")

# Entradas
altura = st.number_input('Informe sua altura (m):', min_value=0.0)
peso = st.number_input("Informe seu peso (kg):", min_value=0.0)

# Botão
if st.button('Calcular'):
    if altura <= 0:
        st.error("Erro: a altura deve ser maior que zero")
    else:
        imc = peso / (altura ** 2)

        if imc < 18.5:
            resultado = 'Muito magro'
        elif imc < 25:
            resultado = 'Peso normal'
            st.balloons()
        elif imc < 30:
            resultado = 'Sobrepeso'
        elif imc < 35:
            resultado = 'Obesidade I'
        elif imc < 40:
            resultado = 'Obesidade II'
        else:
            resultado = 'Obesidade III'

        st.success(f"Seu IMC é {imc:.2f}")
        st.info(resultado)
