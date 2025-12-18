import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# Carregar modelo
model = tf.keras.models.load_model("modelo_fer2013.h5")

# Nomes das classes (na ordem do seu treino)
class_names = ["angry", "disgust", "fear", "happy", "neutral", "sad", "surprise"]

st.title("Reconhecimento de Emoções (FER2013)")
st.write("Envie uma imagem facial para detectar a emoção.")

uploaded_file = st.file_uploader("Escolha uma imagem", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Exibir imagem enviada
    image = Image.open(uploaded_file)

    st.image(image, caption="Imagem enviada", width=200)

    # Pré-processamento
    img = image.convert("L")         # Grayscale
    img = img.resize((48, 48))       # Tamanho do modelo
    img_array = np.array(img) / 255.0
    img_array = img_array.reshape(1, 48, 48, 1)

    # Predição
    prediction = model.predict(img_array)
    pred_idx = np.argmax(prediction)
    pred_label = class_names[pred_idx]

    st.subheader(f"Emoção detectada: **{pred_label}**")

    pred_class = class_names[np.argmax(prediction)]
from database import engine, predicoes
from sqlalchemy import insert

with engine.connect() as conn:
    query = insert(predicoes).values(
        emocao=pred_class,
        arquivo=uploaded_image.name
    )
    conn.execute(query)
    conn.commit()


if st.button("Ver histórico"):
    with engine.connect() as conn:
        result = conn.execute(predicoes.select()).fetchall()
        st.table(result)

