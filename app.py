import streamlit as st

st.title("🏥 Healthcare Assistant Agent")
st.write("Enter your symptoms (Example: fever, cough, headache)")

symptoms = st.text_input("Enter your symptoms:")

if st.button("Get Suggestion"):
    if symptoms:

        symptoms = symptoms.lower()

        # Fever
        if "fever" in symptoms:
            st.subheader("Possible Disease: Viral Fever")
            st.write("✅ Drink plenty of water")
            st.write("✅ Take proper rest")
            st.write("✅ Monitor body temperature")
            st.write("⚠️ Consult a doctor if fever continues.")

        # Cough
        elif "cough" in symptoms:
            st.subheader("Possible Disease: Common Cold")
            st.write("✅ Drink warm water")
            st.write("✅ Avoid cold drinks")
            st.write("✅ Take proper rest")

        # Headache
        elif "headache" in symptoms:
            st.subheader("Possible Disease: Migraine or Stress")
            st.write("✅ Get enough sleep")
            st.write("✅ Reduce screen time")
            st.write("✅ Drink enough water")

        # Cold
        elif "cold" in symptoms:
            st.subheader("Possible Disease: Common Cold")
            st.write("✅ Drink warm fluids")
            st.write("✅ Take steam inhalation")
            st.write("✅ Rest properly")

        # Sore throat
        elif "sore throat" in symptoms:
            st.subheader("Possible Disease: Throat Infection")
            st.write("✅ Gargle with warm salt water")
            st.write("✅ Drink warm liquids")
            st.write("⚠️ Consult a doctor if pain increases.")

        # Stomach pain
        elif "stomach pain" in symptoms:
            st.subheader("Possible Disease: Indigestion or Gastric Problem")
            st.write("✅ Eat light food")
            st.write("✅ Drink enough water")
            st.write("⚠️ Consult a doctor if pain is severe.")

        # Vomiting
        elif "vomiting" in symptoms:
            st.subheader("Possible Disease: Food Poisoning or Infection")
            st.write("✅ Drink ORS")
            st.write("✅ Stay hydrated")
            st.write("⚠️ Seek medical help if vomiting continues.")

        # Diarrhea
        elif "diarrhea" in symptoms:
            st.subheader("Possible Disease: Stomach Infection")
            st.write("✅ Drink ORS and water")
            st.write("✅ Avoid oily food")
            st.write("⚠️ Consult a doctor if severe.")

        # Chest pain
        elif "chest pain" in symptoms:
            st.subheader("Possible Disease: Heart or Muscle Problem")
            st.write("⚠️ Seek immediate medical attention.")
            st.write("⚠️ Do not ignore chest pain.")

        # Body pain
        elif "body pain" in symptoms:
            st.subheader("Possible Disease: Viral Infection or Fatigue")
            st.write("✅ Take rest")
            st.write("✅ Drink plenty of water")

        # Dizziness
        elif "dizziness" in symptoms:
            st.subheader("Possible Disease: Low Blood Pressure or Dehydration")
            st.write("✅ Sit and rest")
            st.write("✅ Drink water")
            st.write("⚠️ Consult a doctor if repeated.")

        # Tiredness
        elif "tiredness" in symptoms:
            st.subheader("Possible Disease: Fatigue or Lack of Sleep")
            st.write("✅ Sleep properly")
            st.write("✅ Eat healthy food")
            st.write("✅ Stay hydrated")

        else:
            st.subheader("Symptoms not found.")
            st.write("⚠️ Please consult a doctor for proper diagnosis.")

    else:
        st.warning("Please enter your symptoms.")