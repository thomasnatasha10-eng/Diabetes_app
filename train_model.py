#run op powershell

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
data = "diabetes_cleaned.csv"
df = pd.read_csv(data)

# Split the dataset into X and y
X = df.drop('Outcome', axis=1)
y = df['Outcome']

# Train the model
model = RandomForestClassifier()
model.fit(X, y)

# Plot feature importance
feature_importances = pd.Series(model.feature_importances_, index=X.columns)
sns.barplot(x=feature_importances, y=feature_importances.index)
plt.title("Feature Importance")
plt.show()

# Save the model
joblib.dump(model, 'diabetes_app_n.pkl')
print("The model is saved successfully")