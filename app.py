import streamlit as st

st.set_page_config(page_title="BMI Calculator", page_icon="⚖️")

st.title("⚖️ BMI Calculator")

st.write("This app calculates your **Body Mass Index (BMI)** based on height (in feet & inches) and weight (in kg).")

# Input fields
weight = st.number_input("Enter your weight (kg):", min_value=10.0, max_value=300.0, step=0.5)
feet = st.number_input("Enter your height (feet):", min_value=1, max_value=8, step=1)
inches = st.number_input("Enter additional height (inches):", min_value=0, max_value=11, step=1)

if st.button("Calculate BMI"):
    # Convert height to meters
    total_inches = (feet * 12) + inches
    height_m = total_inches * 0.0254  # 1 inch = 0.0254 m

    if height_m > 0:
        bmi = weight / (height_m ** 2)
        st.success(f"Your BMI is: {bmi:.2f}")

        # Classification
        if bmi < 18.5:
            st.info("Category: Underweight")
        elif 18.5 <= bmi < 24.9:
            st.success("Category: Normal weight ✅")
        elif 25 <= bmi < 29.9:
            st.warning("Category: Overweight ⚠️")
        else:
            st.error("Category: Obese ❌")
    else:
        st.error("Height must be greater than zero.")
