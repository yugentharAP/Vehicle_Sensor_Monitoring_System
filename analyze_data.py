import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import json
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("Starting model analysis...") # Added print statement

# Load data from the generated JSON file
try:
    with open('scooter_data.json', 'r') as f:
        data = json.load(f)
    print("Data loaded successfully.") # Added print statement
except FileNotFoundError:
    print("ERROR: scooter_data.json not found. Did you run generate_data.py first?")
    exit()

df = pd.DataFrame(data)

# Preprocessing: Define features (X) and target (y)
features = ['motor_temp_c', 'battery_voltage_v', 'vibration_ms2']
target = 'status'

X = df[features]
y = df[target]

print("Splitting data into training and testing sets...") # Added print statement
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
print("Data split complete.") # Added print statement

# Initialize and train the Random Forest Classifier
print("Training the Random Forest model...") # Added print statement
model = RandomForestClassifier(n_estimators=100, max_depth=10, min_samples_leaf=5, random_state=42)
model.fit(X_train, y_train)
print("Model training complete.") # Added print statement

# Make predictions on the test set
print("Making predictions...") # Added print statement
y_pred = model.predict(X_test)

# Evaluate the model
print("\n--- Model Evaluation Results ---")
accuracy = accuracy_score(y_test, y_pred)
print(f"Model Accuracy Score: {accuracy:.2f}\n") # Positive score, 0-1

# Detailed classification report
print("Classification Report:")
print(classification_report(y_test, y_pred, target_names=np.unique(y_test)))

# Confusion Matrix for visualization
cm = confusion_matrix(y_test, y_pred, labels=np.unique(y_test))
plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=np.unique(y_test), yticklabels=np.unique(y_test))
plt.title('Confusion Matrix')
plt.xlabel('Predicted Label')
plt.ylabel('True Label')
print("Displaying Confusion Matrix plot...") # Added print statement
plt.show()

print("Analysis complete.") # Added print statement