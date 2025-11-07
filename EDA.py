import pandas as pd

# Read the dataset
df = pd.read_csv('Diabetes.csv')

# Replace zero values with NaN for key health metrics
for column in ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']:
    df[column] = df[column].replace(0, pd.NA)

# Print null counts after replacement
for column in ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']:
    print(f'{column} nulls: {df[column].isnull().sum()}')

# Drop rows with any null values
df = df.dropna()

# Save the cleaned dataset
df.to_csv('diabetes_cleaned.csv', index=False)

print("Data cleaning complete. Cleaned file saved as 'diabetes_cleaned.csv'")