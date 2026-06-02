
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

df = pd.read_csv('irrigation_dataset_5000_records.csv')

crop_enc = LabelEncoder()
soil_enc = LabelEncoder()

df['crop_type'] = crop_enc.fit_transform(df['crop_type'])
df['soil_type'] = soil_enc.fit_transform(df['soil_type'])

X = df.drop('irrigation', axis=1)
y = df['irrigation']

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42)

model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train,y_train)

print("Accuracy:", model.score(X_test,y_test))

joblib.dump(model,'irrigation_model.pkl')
joblib.dump(crop_enc,'crop_encoder.pkl')
joblib.dump(soil_enc,'soil_encoder.pkl')
