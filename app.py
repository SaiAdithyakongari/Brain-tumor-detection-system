import streamlit as st
import json
import os

from tensorflow.keras.models import load_model
from PIL import Image
import numpy as np


# Page Configuration

st.set_page_config(
    page_title="Brain Tumor Detection System",
    page_icon="🧠",
    layout="wide"
)

# Custom CSS for aesthetics and colorful buttons
st.markdown("""
<style>
    /* Sidebar Gradient Background */
    [data-testid="stSidebar"] {
        background-image: linear-gradient(180deg, #1e3c72 0%, #2a5298 100%);
    }
    [data-testid="stSidebar"] * {
        color: white !important;
    }
    
    /* Button Customization */
    div.stButton > button {
        background: linear-gradient(45deg, #FF512F 0%, #DD2476 100%);
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px 24px;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    div.stButton > button:hover {
        background: linear-gradient(45deg, #DD2476 0%, #FF512F 100%);
        box-shadow: 0 4px 8px 0 rgba(0,0,0,0.2);
        transform: scale(1.05);
    }
</style>
""", unsafe_allow_html=True)


# User File

USER_FILE = "users.json"

model = load_model("brain_tumor_model.h5")
class_names = [
    "glioma",
    "meningioma",
    "notumor",
    "pituitary"
]
USER_FILE = "users.json"

if not os.path.exists(USER_FILE):
    with open(USER_FILE, "w") as f:
        json.dump({}, f)

with open(USER_FILE, "r") as f:
    users = json.load(f)

# ----------------------------------------
# Session State
# ----------------------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "show_reset" not in st.session_state:
    st.session_state.show_reset = False

# ========================================
# LOGIN / REGISTER
# ========================================

if not st.session_state.logged_in:

    st.title("🧠 Brain Tumor Detection System")

    # Sidebar Menu
    menu = st.sidebar.selectbox(
        "Menu",
        ["Login", "Register"],
        key="main_menu"
    )

    # ====================================
    # REGISTER
    # ====================================
    if menu == "Register":

        st.header("Create New Account")

        new_user = st.text_input(
            "Create Username",
            key="reg_username"
        )

        new_pass = st.text_input(
            "Create Password",
            type="password",
            key="reg_password"
        )

        confirm_pass = st.text_input(
            "Confirm Password",
            type="password",
            key="reg_confirm"
        )

        if st.button("Register", key="register_button"):

            if new_user.strip() == "":
                st.warning("Username cannot be empty.")

            elif new_user in users:
                st.error("Username already exists!")

            elif new_pass == "":
                st.warning("Password cannot be empty.")

            elif new_pass != confirm_pass:
                st.error("Passwords do not match!")

            else:
                users[new_user] = new_pass

                with open(USER_FILE, "w") as f:
                    json.dump(users, f)

                st.success("Registration Successful! Please login.")

    # ====================================
    # LOGIN
    # ====================================
    elif menu == "Login":

        st.header("User Login")

        username = st.text_input(
            "Username",
            key="login_username"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login", key="login_button"):

            if username in users and users[username] == password:

                st.session_state.logged_in = True
                st.session_state.username = username

                st.success("Login Successful!")

                st.rerun()

            else:
                st.error("Invalid Username or Password")

        st.write("---")

        # ====================================
        # FORGOT PASSWORD
        # ====================================

        if st.button("Forgot Password?", key="forgot_password"):

            st.session_state.show_reset = True

        if st.session_state.show_reset:

            st.subheader("Reset Password")

            with st.form("reset_form"):

                reset_user = st.text_input(
                    "Username",
                    key="reset_username"
                )

                new_password = st.text_input(
                    "New Password",
                    type="password",
                    key="reset_password"
                )

                confirm_password = st.text_input(
                    "Confirm Password",
                    type="password",
                    key="reset_confirm"
                )

                submit = st.form_submit_button(
                    "Reset Password"
                )

                if submit:

                    if reset_user not in users:
                        st.error("Username not found!")

                    elif new_password != confirm_password:
                        st.error("Passwords do not match!")

                    elif new_password == "":
                        st.warning("Password cannot be empty.")

                    else:

                        users[reset_user] = new_password

                        with open(USER_FILE, "w") as f:
                            json.dump(users, f)

                        st.success("Password Reset Successfully!")



            
# ========================================
# DASHBOARD
# ========================================

else:

    st.sidebar.title("Dashboard")

    def change_page(page_name):
        st.session_state.nav_radio = page_name

    page = st.sidebar.radio(
        "Navigation",
        [
            "🏠 Home",
            "📤 Upload MRI",
            "📊 Model Performance",
            "🧠 Tumor Information",
            "💬 Chatbot Support",
            "🚪 Logout"
        ],
        key="nav_radio"
    )

    # ====================================
    # HOME
    # ====================================

    if page == "🏠 Home":

        st.title("🏠 Brain Tumor Detection Dashboard")
        st.success(f"Welcome {st.session_state.username}! System is currently online and operational.")
        
        st.write("---")
        
        # Real-time Metrics Board
        st.subheader("Live System Metrics")
        m1, m2, m3 = st.columns(3)
        m1.metric("Total Scans Processed", "1,248", "+14% this week")
        m2.metric("System Uptime", "99.9%", "Operational")
        m3.metric("Avg. Prediction Time", "1.2s", "-0.1s")
        
        st.write("---")
        
        # Interactive Activity Chart
        st.subheader("Recent Scan Activity (Last 7 Days)")
        import pandas as pd
        import numpy as np
        # Mock data for the chart
        chart_data = pd.DataFrame(
            np.random.randint(10, 50, size=(7, 1)),
            columns=['Scans Processed'],
            index=(pd.date_range(end=pd.Timestamp.today(), periods=7)).strftime('%b %d')
        )
        st.area_chart(chart_data)
        
        st.write("---")
        
        # Feature Cards / App Overview
        st.subheader("App Overview")
        col1, col2 = st.columns(2)
        
        with col1:
            st.info("📤 **Upload MRI**: Upload an MRI scan and use our CNN model to predict the tumor type.")
            st.button("Go to Upload MRI", on_click=change_page, args=("📤 Upload MRI",), use_container_width=True)
            
            st.warning("📊 **Model Performance**: View real-time accuracy and loss metrics of the AI model.")
            st.button("View Performance", on_click=change_page, args=("📊 Model Performance",), use_container_width=True)
            
        with col2:
            st.success("🧠 **Tumor Information**: Browse our medical database to learn about different brain tumors.")
            st.button("Read Information", on_click=change_page, args=("🧠 Tumor Information",), use_container_width=True)
            
            st.error("💬 **Chatbot Support**: Have questions? Get instant answers from our live Chatbot!")
            st.button("Start Chat", on_click=change_page, args=("💬 Chatbot Support",), use_container_width=True)

    # ====================================
    # UPLOAD MRI
    # ====================================
    elif page == "📤 Upload MRI":

        st.title("📤 Upload MRI Image")

        uploaded_file = st.file_uploader(
            "Choose MRI Image",
            type=["jpg", "jpeg", "png"]
        )

        if uploaded_file is not None:

            st.image(uploaded_file, caption="Uploaded MRI Image", width=300)

            if st.button("Predict Tumor"):
                # Read and convert image
                img_pil = Image.open(uploaded_file).convert("RGB")
                img_pil = img_pil.resize((224, 224))
                img_array = np.array(img_pil)
                
                # MRI Validation Heuristic (MRIs are grayscale)
                r, g, b = img_array[:,:,0], img_array[:,:,1], img_array[:,:,2]
                diff_rg = np.mean(np.abs(r.astype(int) - g.astype(int)))
                diff_rb = np.mean(np.abs(r.astype(int) - b.astype(int)))
                diff_gb = np.mean(np.abs(g.astype(int) - b.astype(int)))
                
                # Threshold of 15 for color variance
                if diff_rg > 15 or diff_rb > 15 or diff_gb > 15:
                    st.error("⚠️ Invalid Image Detected!")
                    st.warning("This image does not appear to be a standard Brain MRI scan (too much color). Please upload a valid MRI image.")
                else:
                    # Normalize
                    img_array = img_array.astype("float32") / 255.0
                    # Add batch dimension
                    img_array = np.expand_dims(img_array, axis=0)
                    
                    # Predict
                    prediction = model.predict(img_array)
                    predicted_index = np.argmax(prediction)
                    predicted_class = class_names[predicted_index]
                    confidence = np.max(prediction) * 100
                    
                    # If it passed the grayscale check but confidence is suspiciously low
                    if confidence < 50:
                        st.warning(f"Low confidence ({confidence:.2f}%). The image might not be a clear MRI scan.")
                        
                    st.success("Prediction Completed Successfully!")
                    st.subheader("Prediction Result")
                    st.write(f"**Tumor Type:** {predicted_class}")
                    st.write(f"**Confidence:** {confidence:.2f}%")

    # MODEL PERFORMANCE
    # ====================================

    elif page == "📊 Model Performance":

        st.title("📊 Model Performance")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Accuracy",
                "81.5%"
            )

        with col2:
            st.metric(
                "Loss",
                "0.7396"
            )

        st.write("---")

        st.subheader("Model Details")

        st.write("Model : CNN")

        st.write("Framework : TensorFlow")

        st.write("Dataset : Brain MRI Dataset")

    # ====================================
    # TUMOR INFORMATION
    # ====================================

    elif page == "🧠 Tumor Information":

        st.title("🧠 Brain Tumor Information")

        st.subheader("Glioma")

        st.write(
            "Glioma develops from glial cells in the brain."
        )

        st.subheader("Meningioma")

        st.write(
            "Meningioma develops from the membranes surrounding the brain."
        )

        st.subheader("Pituitary Tumor")

        st.write(
            "Pituitary tumors occur in the pituitary gland."
        )

        st.subheader("No Tumor")

        st.write(
            "MRI image appears normal without any tumor."
        )

  

    # ====================================
    # CHATBOT SUPPORT
    # ====================================

    elif page == "💬 Chatbot Support":

        st.title("💬 Chatbot Support")
        st.write("Welcome to our Chatbot Support. How can I help you regarding brain tumors?")

        if "messages" not in st.session_state:
            st.session_state.messages = []

        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        if prompt := st.chat_input("Type your message here..."):
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            # Simple mock response logic
            response = "I'm a simple assistant. Currently, I can only provide general support. Please consult a medical professional for accurate medical advice."
            if "tumor" in prompt.lower() or "brain" in prompt.lower():
                response = "Brain tumors can be of various types like Glioma, Meningioma, or Pituitary. You can check the 'Tumor Information' section for more details."
            elif "hello" in prompt.lower() or "hi" in prompt.lower():
                response = "Hello! How can I assist you with the Brain Tumor Detection System today?"

            st.session_state.messages.append({"role": "assistant", "content": response})
            with st.chat_message("assistant"):
                st.markdown(response)

    # ====================================
    # LOGOUT
    # ====================================

    elif page == "🚪 Logout":

        st.session_state.logged_in = False

        st.session_state.username = ""

        st.success("Logged Out Successfully!")

        st.rerun()