import streamlit as st
import pandas as pd
import pickle


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="wide"
)


# ============================================================
# LOAD TRAINED MODEL
# ============================================================

@st.cache_resource
def load_model():

    with open("best_house_price_model.pkl", "rb") as file:
        model = pickle.load(file)

    return model


model = load_model()


# ============================================================
# TITLE
# ============================================================

st.title("🏠 House Price Prediction")

st.write(
    "Enter the house details below to predict the estimated house price."
)

st.divider()


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.header("About")

st.sidebar.info(
    """
    This application uses a Machine Learning model
    to predict house prices.

    The model was trained using multiple regression
    algorithms and the best-performing model was saved
    as a PKL file.
    """
)


# ============================================================
# USER INPUT
# ============================================================

st.header("Enter House Details")


col1, col2 = st.columns(2)


with col1:

    area = st.number_input(
        "Area",
        min_value=0.0,
        value=1000.0,
        step=10.0
    )

    bedrooms = st.number_input(
        "Bedrooms",
        min_value=0,
        value=2,
        step=1
    )

    bathrooms = st.number_input(
        "Bathrooms",
        min_value=0.0,
        value=1.0,
        step=1.0
    )


with col2:

    stories = st.number_input(
        "Stories",
        min_value=0,
        value=1,
        step=1
    )

    parking = st.number_input(
        "Parking",
        min_value=0,
        value=1,
        step=1
    )


# ============================================================
# PREDICTION BUTTON
# ============================================================

st.divider()

if st.button(
    "🔮 Predict House Price",
    use_container_width=True
):

    # Create input DataFrame
    input_data = pd.DataFrame({

        "Area": [area],

        "Bedrooms": [bedrooms],

        "Bathrooms": [bathrooms],

        "Stories": [stories],

        "Parking": [parking]

    })


    # Make prediction
    prediction = model.predict(input_data)


    # Display result
    st.success("Prediction completed successfully!")

    st.metric(
        label="Estimated House Price",
        value=f"{prediction[0]:,.2f}"
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "House Price Prediction System | Machine Learning + Streamlit"
)

