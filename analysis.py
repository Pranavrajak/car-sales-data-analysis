# Car Sales Data Analysis (Styled + Font Version)

import pandas as pd
import matplotlib.pyplot as plt

# Global style + font
plt.style.use('ggplot')
plt.rcParams['font.family'] = 'Arial'
plt.rcParams['font.size'] = 12
plt.rcParams['axes.titlesize'] = 16
plt.rcParams['axes.titleweight'] = 'bold'
plt.rcParams['axes.labelsize'] = 12

# Load dataset
df = pd.read_excel(r"E:\document and files\Car_sales.xlsx")

# Data cleaning
df = df.dropna()

print(df.info())
print(df.describe())

#  Top Selling Companies
top_companies = df.groupby('Manufacturer')['Sales_in_thousands'].sum().sort_values(ascending=False)

plt.figure(figsize=(10,6))
top_companies.head(5).plot(
    kind='bar',
    color=['#FF6B6B','#4ECDC4','#45B7D1','#FFA07A','#98D8C8']
)

plt.title("Top 5 Car Manufacturers", fontweight='bold')
plt.xlabel("Manufacturer")
plt.ylabel("Sales")
plt.xticks(rotation=45, fontweight='bold')
plt.grid(True)
plt.show()


#  Price vs Sales
plt.figure(figsize=(10,6))
plt.scatter(
    df['Price_in_thousands'],
    df['Sales_in_thousands'],
    color='#6A5ACD',
    alpha=0.7
)

plt.title("Price vs Sales", fontweight='bold')
plt.xlabel("Price")
plt.ylabel("Sales")
plt.grid(True)
plt.show()


#  Mileage vs Sales
plt.figure(figsize=(10,6))
plt.scatter(
    df['Fuel_efficiency'],
    df['Sales_in_thousands'],
    color='#20B2AA',
    alpha=0.7
)

plt.title("Mileage vs Sales", fontweight='bold')
plt.xlabel("Fuel Efficiency")
plt.ylabel("Sales")
plt.grid(True)
plt.show()


#  Horsepower vs Performance
plt.figure(figsize=(10,6))
plt.scatter(
    df['Horsepower'],
    df['Power_perf_factor'],
    color='#FF8C00',
    alpha=0.7
)

plt.title("Horsepower vs Performance", fontweight='bold')
plt.xlabel("Horsepower")
plt.ylabel("Performance")
plt.grid(True)
plt.show()


#  Vehicle Type Analysis
type_sales = df.groupby('Vehicle_type')['Sales_in_thousands'].sum()

plt.figure(figsize=(8,5))
type_sales.plot(
    kind='bar',
    color=['#FFB347','#77DD77']
)

plt.title("Vehicle Type Sales Comparison", fontweight='bold')
plt.xlabel("Vehicle Type")
plt.ylabel("Sales")
plt.show()


#  Insights
print("\nInsights:")
print("- Affordable cars have higher sales")
print("- Fuel-efficient cars are popular")
print("- High horsepower relates to better performance")
print("- Some manufacturers dominate the market")