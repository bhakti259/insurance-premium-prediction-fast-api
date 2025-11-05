# Load the pre-trained model
import pickle
import pandas as pd



with open("model/model.pkl", "rb") as f:
    model_data = pickle.load(f)
    model = model_data["model"]  # Use the pipeline inside the dict
    model_columns = model_data["model_columns"]  # Optional if you need it
    
print(f"Model sklearn version: {model_data.get('sklearn_version', 'Unknown')}")
print(f"Model type: {type(model)}")
print(f"Model steps: {model.steps if hasattr(model, 'steps') else 'Not a pipeline'}")

import sklearn
print(f"Scikit-learn version: {sklearn.__version__}")

def predict_output(user_input: dict):
    input_df = pd.DataFrame(user_input)
    output = model.predict(input_df)[0]
    return output


