import pickle

# Load the Python script from the downloaded .py file
with open('spam mail task wala.py', 'r') as py_file:
    python_script = py_file.read()

# Save the Python script as a pickle file
with open('notebook_script.pkl', 'wb') as pickle_file:
    pickle.dump(python_script, pickle_file)
