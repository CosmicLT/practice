import streamlit as st
import pandas as pd
import numpy as np
import pickle


# Load the trained model
with open('notebook_script.pkl', 'rb') as file:
    classifier_model = pickle.load(file)

# Create the Streamlit app
def main():
    st.title('Spam Email Classifier')

    # User input for message
    message = st.text_area('Enter the email message here:', '')

    if st.button('Classify'):
        # Preprocess the input text (if needed)
        # ...

        # Use the classifier_model to predict
        prediction = classifier_model.predict([message])[0]

        if prediction == 0:
            st.error('This email is classified as SPAM.')
        else:
            st.success('This email is NOT SPAM.')

if __name__ == '__main__':
    main()
