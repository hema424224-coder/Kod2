from sklearn.linear_model import LinearRegression

z = [[10], [20], [30], [40]]
y = [100, 400, 900, 1600]

model = LinearRegression()
model.fit(z, y)

tahmin = model.predict([[50]])
print(tahmin) 
