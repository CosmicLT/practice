import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

# Load the spam mail dataset (assuming you have a CSV file named 'spam_mail_dataset.csv')
data = pd.read_csv('spam_mail_dataset.csv')

# Preprocess the data and create TF-IDF vectors
tfidf_vectorizer = TfidfVectorizer()
X = tfidf_vectorizer.fit_transform(data['Message'])
y = data['Category']

# Train the Naive Bayes classifier
naive_bayes_classifier = MultinomialNB()
naive_bayes_classifier.fit(X, y)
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

# Define the Streamlit app
def main():
    st.title('Spam Mail Classification')

    # User input for the email message
    user_input = st.text_area('Enter the email message:', '')

    if st.button('Classify'):
        # Convert the user input to a TF-IDF vector
        user_input_vector = tfidf_vectorizer.transform([user_input])

        # Make prediction using the Naive Bayes classifier
        prediction = naive_bayes_classifier.predict(user_input_vector)[0]

        if prediction == 'spam':
            st.error('This email is classified as SPAM.')
        else:
            st.success('This email is classified as HAM (non-spam).')

if __name__ == '__main__':
    main()
