import streamlit as st

st.title('Welcome to BMI Calculator')

weight = st.number_input("Enter your weight in Kg")
status = st.radio("Select Your height Format : ", options=("cm","m","ft"))

try:
    if status == "cm":
        height = st.number_input("Enter your height in Centimeter",value=1)
        bmi = weight/((height/100)**2)
    elif status == "m":
        height = st.number_input("Enter your height in Meters",value=1)
        bmi = weight/((height)**2)
    else:
        height = st.number_input("Enter your height in feets",value=1)
        bmi = weight/((height*3.28)**2)
except:
    print('Zero division Error')

if(st.button("Calculate BMI")):
    st.write("Your BMI index is {}".format(round(bmi)))

    if bmi < 16:
        st.error("You are Extremely underweight")
    elif (bmi>=16 and bmi<18.5):
        st.warning("You are Underweight")
    elif (bmi>=18.5 and bmi<25):
        st.success("You are Healthy")
    elif (bmi>=25 and bmi<30):
        st.warning("You are Overweight")
    elif bmi>=30:
        st.error("You are extremely OverWeight")