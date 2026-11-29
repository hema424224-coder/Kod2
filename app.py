
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from sklearn.linear_model import LinearRegression

app = FastAPI()

z = [[10], [20], [30], [40]]
y = [100, 400, 900, 1600]

model = LinearRegression()
model.fit(z, y)

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
    <body style="font-family:Arial;text-align:center;padding:50px">
        <h1>Makine Öğrenmesi Modeli</h1>
        <form action="/predict">
            <input name="value" type="number" placeholder="Bir sayı gir" required>
            <button type="submit">Tahmin Et</button>
        </form>
    </body>
    </html>
    """

@app.get("/predict", response_class=HTMLResponse)
def predict(value: float):
    result = model.predict([[value]])[0]
    return f"<h1>Tahmin sonucu: {result:.2f}</h1><a href='/'>Geri dön</a>"
  
