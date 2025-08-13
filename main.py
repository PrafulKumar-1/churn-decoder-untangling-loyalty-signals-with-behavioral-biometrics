import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import imblearn
from imblearn.over_sampling import SMOTE

# Generate synthetic data
np.random.seed(42)
n_samples = 1000

data = {
    'avg_typing_speed': np.random.normal(loc=60, scale=20, size=n_samples),
    'mouse_movement': np.random.normal(loc=1000, scale=300, size=n_samples),
    'session_duration': np.random.normal(loc=30, scale=10, size=n_samples),
    'activity_frequency': np.random.poisson(lam=5, size=n_samples),
    'churned': np.random.choice([0, 1], size=n_samples, p=[0.8, 0.2]) # Imbalanced dataset
}

df = pd.DataFrame(data)

# Data preprocessing
X = df.drop('churned', axis=1)
y = df['churned']

# Handle imbalanced data using SMOTE
smote = SMOTE(random_state=42)
X_resampled, y_resampled = smote.fit_resample(X, y)

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X_resampled, y_resampled, test_size=0.2, random_state=42)

# Feature scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Train a Gaussian Naive Bayes model
model = GaussianNB()
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
conf_matrix = confusion_matrix(y_test, y_pred)
class_report = classification_report(y_test, y_pred)

print(f"Accuracy: {accuracy}")
print(f"Confusion Matrix:\n{conf_matrix}")
print(f"Classification Report:\n{class_report}")