#!/usr/bin/env python
# coding: utf-8

# In[ ]:


Introduction to Spam Email Classification:

Spam email classification is a task in the field of natural language processing and machine learning, where the goal is to automatically identify and distinguish between legitimate (non-spam or ham) and unsolicited (spam) emails. Spam emails are unwanted messages that often contain advertisements, phishing attempts, or malicious content. On the other hand, non-spam emails are legitimate messages sent by known senders for legitimate purposes.

Email filtering plays a crucial role in managing the overwhelming amount of emails received daily. The automatic identification of spam emails helps users save time, protect against potential security threats, and maintain an organized inbox.

Impact on Email Filtering:

The impact of spam email classification on email filtering is significant and far-reaching:

Improved User Experience: By filtering out spam emails, users can focus on relevant and important emails, leading to an enhanced email browsing experience.

Time Efficiency: Spam classification reduces the time spent manually sifting through unwanted emails, allowing users to be more productive.

Enhanced Security: Identifying and blocking phishing attempts and malicious content in spam emails helps protect users from potential cyber threats.

Resource Management: Efficient spam filtering reduces the load on email servers and storage, optimizing resource usage.

Business Relevance: For organizations, spam classification ensures that critical communication is not lost in the clutter, improving communication efficiency.

Overview of Classification Algorithms for Spam Email Classification:

Various machine learning algorithms can be used for spam email classification. Some commonly used algorithms include:

Naive Bayes Classifier: Naive Bayes is a probabilistic algorithm based on Bayes' theorem. It is computationally efficient and works well for text classification tasks like spam email filtering.

Support Vector Machines (SVM): SVM is a powerful algorithm that works well for both linear and non-linear classification tasks. It separates data points into different classes by finding the best hyperplane.

Random Forest: Random Forest is an ensemble learning method that combines multiple decision trees to improve classification accuracy and handle complex datasets.

Gradient Boosting: Gradient Boosting is another ensemble learning technique that builds multiple weak learners sequentially to create a strong classifier.


# In[1]:


# importing libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# In[2]:


df=pd.read_csv('mail_data.csv')
print(df)


# In[3]:


data = df.where((pd.notnull(df)),'')


# In[4]:


df.info()


# In[5]:


data.shape


# In[6]:


data.loc[data['Category'] == 'spam','Category',] =0
data.loc[data['Category'] == 'ham','Category',] =1


# In[7]:


x = data['Message']
y = data['Category']
print(x)
print(y)
num_rows = df.shape[0]
print(num_rows)


# In[8]:


# text processing
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer



# Download stopwords and punkt tokenizer from NLTK
nltk.download('stopwords')
nltk.download('punkt')
def text_processing(text):
    # Convert text to lowercase
    text_lower = text.lower()

    # Tokenize the text
    tokens = word_tokenize(text_lower)

    # Remove stop words and special characters
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [word for word in tokens if word not in stop_words and word.isalnum()]

    # Stem the remaining words
    stemmer = PorterStemmer()
    stemmed_tokens = [stemmer.stem(word) for word in filtered_tokens]

    # Join the processed words back into a single string
    processed_text = " ".join(stemmed_tokens)

    return processed_text

data['Processed_Message'] = data['Message'].apply(text_processing)

print(data)


# In[9]:


class_distribution = df['Category'].value_counts()

print("Class Distribution:")
print(class_distribution)

# Visualize the class distribution using a bar plot
plt.figure(figsize=(6, 4))
plt.bar(class_distribution.index, class_distribution.values, color=['red', 'green'])
plt.xlabel('Class category')
plt.ylabel('Number of Emails')

data['tokenized_message'] = data['Message'].apply(word_tokenize)

# Flatten the list of tokenized words to count word frequencies
all_words = [word for sublist in data['tokenized_message'] for word in sublist]

# Create a histogram to visualize the frequency of words in the entire dataset
plt.figure(figsize=(10, 6))
plt.hist(all_words, bins=50, color='skyblue', edgecolor='black')
plt.xlabel('Words')
plt.ylabel('Frequency')
plt.title('Word Frequency in Entire Dataset')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()
# Create histograms for each category
categories = data['category'].unique()
for category in categories:
    words_in_category = [word for sublist in data[data['category'] == category]['tokenized_message'] for word in sublist]
    
    plt.figure(figsize=(10, 6))
    plt.hist(words_in_category, bins=50, color='skyblue', edgecolor='black')
    plt.xlabel('Words')
    plt.ylabel('Frequency')
    plt.title(f'Word Frequency in Category: {category}')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()


# In[ ]:


def calculate_text_length(text):
    return len(text)

# Function to calculate the number of words in text
def calculate_word_count(text):
    words = nltk.word_tokenize(text)
    return len(words)

# Function to calculate the number of sentences in text
def calculate_sentence_count(text):
    sentences = nltk.sent_tokenize(text)
    return len(sentences)

# Create a new DataFrame to hold the calculated values
calculated_data = pd.DataFrame()

# Calculate and store the values in the new DataFrame
calculated_data['Message'] = data['Message']
calculated_data['Text Length'] = data['Message'].apply(calculate_text_length)
calculated_data['Word Count'] = data['Message'].apply(calculate_word_count)
calculated_data['Sentence Count'] = data['Message'].apply(calculate_sentence_count)


plt.figure(figsize=(8, 6))
plt.bar(data.index, data['Text Length'])
plt.xlabel('Entry Index')
plt.ylabel('Text Length (Number of Characters)')
plt.title('Bar Plot for Text Length')
plt.show()
Bar Plot for Word Count:

plt.figure(figsize=(8, 6))
plt.bar(data.index, data['Word Count'])
plt.xlabel('Entry Index')
plt.ylabel('Word Count')
plt.title('Bar Plot for Word Count')
plt.show()
Bar Plot for Sentence Count:

plt.figure(figsize=(8, 6))
plt.bar(data.index, data['Sentence Count'])
plt.xlabel('Entry Index')
plt.ylabel('Sentence Count')
plt.title('Bar Plot for Sentence Count')
plt.show()
Histogram for Text Length:

plt.figure(figsize=(8, 6))
plt.hist(data['Text Length'], bins=20, color='skyblue', edgecolor='black')
plt.xlabel('Text Length (Number of Characters)')
plt.ylabel('Frequency')
plt.title('Histogram for Text Length')
plt.show()
Histogram for Word Count:

plt.figure(figsize=(8, 6))
plt.hist(data['Word Count'], bins=20, color='lightgreen', edgecolor='black')
plt.xlabel('Word Count')
plt.ylabel('Frequency')
plt.title('Histogram for Word Count')
plt.show()
Histogram for Sentence Count:

plt.figure(figsize=(8, 6))
plt.hist(data['Sentence Count'], bins=10, color='orange', edgecolor='black')
plt.xlabel('Sentence Count')
plt.ylabel('Frequency')
plt.title('Histogram for Sentence Count')
plt.show()
Scatter Plot:

plt.figure(figsize=(8, 6))
plt.scatter(data['Text Length'], data['Word Count'], color='purple', alpha=0.5)
plt.xlabel('Text Length (Number of Characters)')
plt.ylabel('Word Count')
plt.title('Scatter Plot: Text Length vs. Word Count')
plt.show()
Box Plot:

plt.figure(figsize=(8, 6))
plt.boxplot([data['Text Length'], data['Word Count'], data['Sentence Count']], labels=['Text Length', 'Word Count', 'Sentence Count'])
plt.ylabel('Count')
plt.title('Box Plot: Text Length, Word Count, and Sentence Count')
plt.show()
Pair Plot:

import seaborn as sns

sns.pairplot(data[['Text Length', 'Word Count', 'Sentence Count']])
plt.show()


# In[ ]:


# vectorization
from sklearn.feature_extraction.text import TfidfVectorizer
tfidf_vectorizer = TfidfVectorizer()
tfidf_matrix = tfidf_vectorizer.fit_transform(documents)
tfidf_df = pd.DataFrame(tfidf_matrix.toarray(), columns=tfidf_vectorizer.get_feature_names_out())
print(tfidf_df)


# In[ ]:


from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

X_train, X_test, y_train, y_test = train_test_split(tfidf_matrix, labels, test_size=0.2, random_state=42)


# In[ ]:


print(x.shape)
print(x_train.shape)
print(x_test.shape)


# In[ ]:


feature_extraction = TfidfVectorizer(min_df=1, stop_words='english', lowercase=True)
x_train_feature = feature_extraction.fit_transform(x_train)
x_test_feature = feature_extraction.transform(x_test)
y_train = y_train.astype('int')
y_test=y_test.astype('int')


# In[ ]:


naive_bayes_classifier = MultinomialNB()
naive_bayes_classifier.fit(X_train, y_train)
y_pred = naive_bayes_classifier.predict(X_test)


# In[ ]:


# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average='weighted')
recall = recall_score(y_test, y_pred, average='weighted')
f1 = f1_score(y_test, y_pred, average='weighted')

# Store evaluation results in a dictionary
evaluation_results = {
    'Metric': ['Accuracy', 'Precision', 'Recall', 'F1 Score'],
    'Value': [accuracy, precision, recall, f1]
}

# Create a DataFrame from the evaluation_results
results_table = pd.DataFrame(evaluation_results)


# In[ ]:


from sklearn.ensemble import RandomForestClassifier
# Train the Random Forest classifier
random_forest_classifier = RandomForestClassifier(n_estimators=100, random_state=42)
random_forest_classifier.fit(X_train, y_train)


# In[ ]:


# Make predictions on the test data
y_pred = random_forest_classifier.predict(X_test)
accuracys= accuracy_score(y_test, y_pred)
precisions = precision_score(y_test, y_pred, average='weighted')
recalls = recall_score(y_test, y_pred, average='weighted')
f1s = f1_score(y_test, y_pred, average='weighted')

evaluation_result = {
    'Metric': ['Accuracy', 'Precision', 'Recall', 'F1 Score'],
    'Value': [accuracys, precisions, recalls, f1s]
}

# Create a DataFrame from the evaluation_results
results_tables = pd.DataFrame(evaluation_result)


# Display the table
print(results_tables)


# In[ ]:





# In[ ]:





# In[ ]:




