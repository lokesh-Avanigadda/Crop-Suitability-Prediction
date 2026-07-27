'''import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

# 1. Dataset with ONLY Environmental, Agronomy, and Logistical Inputs (14 features)
np.random.seed(42)
num_samples = 1500

# 1. Dataset with 15 features (Added Soil Type)
np.random.seed(42)
num_samples = 1500

data = {
    # Step 1: Soil & Climate
    'nitrogen': np.random.randint(0, 140, num_samples),
    'phosphorus': np.random.randint(5, 145, num_samples),
    'potassium': np.random.randint(5, 205, num_samples),
    'soil_type': np.random.randint(1, 6, num_samples), # <-- NEW (1 to 5)
    'ph_level': np.random.uniform(4.5, 8.5, num_samples),
    'temperature': np.random.uniform(10.0, 40.0, num_samples),
    'humidity': np.random.uniform(20.0, 90.0, num_samples),
    'rainfall': np.random.uniform(50.0, 300.0, num_samples),
    'topography': np.random.choice([1, 2, 3], num_samples), 
    
    # Step 2: Agronomy
    'crop_rotation_history': np.random.choice([1, 2, 3], num_samples),
    'pest_disease_risk': np.random.randint(1, 11, num_samples),
    'crop_duration_days': np.random.randint(60, 240, num_samples),
    
    # Step 3: Logistics
    'distance_to_market': np.random.uniform(5.0, 150.0, num_samples),
    'water_necessity': np.random.randint(1, 6, num_samples),
    'cold_storage_available': np.random.choice([0, 1], num_samples)
}

crops = [
    'Wheat', 'Rice', 'Maize', 'Jowar', 'Bajra', 'Ragi', 
    'Gram', 'Tur', 'Moong', 'Urad', 'Masur', 
    'Sugarcane', 'Tobacco', 'Cotton', 'Jute', 
    'Groundnut', 'Mustard', 'Soybean', 'Sunflower', 'Sesame', 
    'Tea', 'Coffee', 'Rubber', 'Coconut', 
    'Black Pepper', 'Cardamom', 'Turmeric', 'Chillies', 'Tomato', 'Onion'
]

# When generating your synthetic data:
# y = np.random.choice(crop_names, num_samples)

target = [crops[i % len(crops)] for i in range(num_samples)]

df = pd.DataFrame(data)
df['label'] = target

X = df.drop('label', axis=1)
y = df['label']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Training the Multi-Step Input model...")
model = RandomForestClassifier(n_estimators=150, random_state=42)
model.fit(X_train, y_train)

joblib.dump(model, 'model.pkl')
print("Model saved successfully!")
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn import metrics

from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
data=pd.read_csv('/static/mlproject.csv')
data.head(5)
data.tail(5)
data.isnull().sum()
x=data.drop('Output_Recommended_Crop',axis=1)
y=data.Output_Recommended_Crop
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=2)
print(x_train)
print(x_test)
print(y_train)
print(y_test)
model=RandomForestRegressor(random_state=2)
print("Expected input features (columns of x_encoded):")
print(x_encoded.columns.tolist())


sample_input_data = x_encoded.iloc[0].values


input_data_reshaped = sample_input_data.reshape(1, -1)


prediction = model.predict(input_data_reshaped)

print("\nSample input data (first row of x_encoded):")
print(sample_input_data)
print("\nPredicted Recommended Crop:")
print(prediction)
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

# 1. Dataset with ONLY Environmental, Agronomy, and Logistical Inputs (14 features)
np.random.seed(42)
num_samples = 1500

# 1. Dataset with 15 features (Added Soil Type)
np.random.seed(42)
num_samples = 1500

data = {
    # Step 1: Soil & Climate
    'nitrogen': np.random.randint(0, 140, num_samples),
    'phosphorus': np.random.randint(5, 145, num_samples),
    'potassium': np.random.randint(5, 205, num_samples),
    'soil_type': np.random.randint(1, 6, num_samples), # <-- NEW (1 to 5)
    'ph_level': np.random.uniform(4.5, 8.5, num_samples),
    'temperature': np.random.uniform(10.0, 40.0, num_samples),
    'humidity': np.random.uniform(20.0, 90.0, num_samples),
    'rainfall': np.random.uniform(50.0, 300.0, num_samples),
    'topography': np.random.choice([1, 2, 3], num_samples), 
    
    # Step 2: Agronomy
    'crop_rotation_history': np.random.choice([1, 2, 3], num_samples),
    'pest_disease_risk': np.random.randint(1, 11, num_samples),
    'crop_duration_days': np.random.randint(60, 240, num_samples),
    
    # Step 3: Logistics
    'distance_to_market': np.random.uniform(5.0, 150.0, num_samples),
    'water_necessity': np.random.randint(1, 6, num_samples),
    'cold_storage_available': np.random.choice([0, 1], num_samples)
}

crops = [
    'Wheat', 'Rice', 'Maize', 'Jowar', 'Bajra', 'Ragi', 
    'Gram', 'Tur', 'Moong', 'Urad', 'Masur', 
    'Sugarcane', 'Tobacco', 'Cotton', 'Jute', 
    'Groundnut', 'Mustard', 'Soybean', 'Sunflower', 'Sesame', 
    'Tea', 'Coffee', 'Rubber', 'Coconut', 
    'Black Pepper', 'Cardamom', 'Turmeric', 'Chillies', 'Tomato', 'Onion'
]

# When generating your synthetic data:
# y = np.random.choice(crop_names, num_samples)

target = [crops[i % len(crops)] for i in range(num_samples)]

df = pd.DataFrame(data)
df['label'] = target

X = df.drop('label', axis=1)
y = df['label']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Training the Multi-Step Input model...")
model = RandomForestClassifier(n_estimators=150, random_state=42)
model.fit(X_train, y_train)

joblib.dump(model, 'model.pkl')
print("Model saved successfully!")
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn import metrics

from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
data=pd.read_csv('C:\\Users\\hariv\\OneDrive\\Desktop\\mini version 2\\mlproject_dataset.csv') 
data.head(5)
data.tail(5)
data.isnull().sum()
x=data.drop('Output_Recommended_Crop',axis=1)
y=data.Output_Recommended_Crop
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=2)
print(x_train)
print(x_test)
print(y_train)
print(y_test)
model=RandomForestRegressor(random_state=2)
 
categorical_cols = x.select_dtypes(include=['object']).columns


x_encoded = pd.get_dummies(x, columns=categorical_cols, drop_first=True)

print(x_encoded.head())
x_train,x_test,y_train,y_test=train_test_split(x_encoded,y,test_size=0.2,random_state=2)
model=RandomForestClassifier(random_state=2)
model.fit(x_train,y_train)
test_data=model.predict(x_test)
from sklearn.metrics import accuracy_score

accuracy = accuracy_score(y_test, test_data)
print("Accuracy Score : ", accuracy)
print("Expected input features (columns of x_encoded):")
print(x_encoded.columns.tolist())


sample_input_data = x_encoded.iloc[0].values


input_data_reshaped = sample_input_data.reshape(1, -1)


prediction = model.predict(input_data_reshaped)

print("\nSample input data (first row of x_encoded):")
print(sample_input_data)
print("\nPredicted Recommended Crop:")
print(prediction)'''
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

print("Loading dataset...")
# Make sure this path is correct for your PC!
file_path = 'mlproject.csv'

try:
    df = pd.read_csv('C:\\Users\\lokesh\\Downloads\\mini version 2\\static\\mlproject.csv')
    print("Dataset loaded successfully!")
except FileNotFoundError:
    print(f"CRITICAL ERROR: Could not find the file at {file_path}")
    exit()

# 1. Map the text in the CSV to match the numbers sent by your HTML dropdowns
soil_map = {'Alluvial': 1, 'Black': 2, 'Red': 3, 'Laterite': 4, 'Clay': 5, 'Loamy': 6}
topo_map = {'Plain': 1, 'Plateau': 2, 'Hilly': 3}
crop_map = {'Pulse': 1, 'Cereal': 2, 'Oilseed': 3, 'dont_know': 4}

df['Input_Soil_Type'] = df['Input_Soil_Type'].map(soil_map)
df['Input_Topography'] = df['Input_Topography'].map(topo_map)
df['Input_Previous_Crop_Family'] = df['Input_Previous_Crop_Family'].map(crop_map)

# 2. Grab ONLY the 13 Input Columns (No data leakage!)
X = df[[
    'Input_Nitrogen', 'Input_Phosphorous', 'Input_Potassium', 'Input_Soil_Type', 
    'Input_Soil_pH', 'Input_Soil_Temp_C', 'Input_Humidity_Percent', 'Input_Rainfall_mm', 
    'Input_Topography', 'Input_Previous_Crop_Family', 'Input_Distance_to_Markets_km', 
    'Input_Water_Availability_1_5', 'Input_Cold_Storage_Facility'
]]

y = df['Output_Recommended_Crop']

# 3. Split and Train
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("\nTraining the RandomForest model...")
model = RandomForestClassifier(n_estimators=150, random_state=42)
model.fit(X_train, y_train)

# 4. Evaluate and Save
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
print(f"\nModel Accuracy Score: {accuracy * 100:.2f}%")

joblib.dump(model, 'model.pkl')
print("Model saved successfully as 'model.pkl'!")