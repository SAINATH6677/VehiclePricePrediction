import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression


data = pd.read_csv("vehicle.csv")

x = data[['age_years', 'mileage_km', 'engine_l']]
y = data[['price_usd']]

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2,random_state=42)

model = LinearRegression()
model.fit(x_train, y_train)


def predict_price(age_years, mileage_km, engine_l):
    features = [[age_years, mileage_km, engine_l]]
    predicted_price = model.predict(features)[0]
    return predicted_price


def get_data():
    return data

def plot_data():
    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='age_years', y='price_usd', data=data, color='blue', label='Age vs Price')
    sns.scatterplot(x='mileage_km', y='price_usd', data=data, color='green', label='Mileage vs Price')
    sns.scatterplot(x='engine_l', y='price_usd', data=data, color='red', label='Engine Size vs Price')
    plt.title('Vehicle Price Analysis')
    plt.xlabel('Features')
    plt.ylabel('Price (USD)')
    plt.legend()
    return plt
