from flask import Flask, render_template, request
import pandas as pd
from sklearn.linear_model import LinearRegression
app=Flask(__name__)
df=pd.read_csv('book3.csv')
X=df[['Open']]
y=df['Close']
model = LinearRegression()
model.fit(X,y)
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/predict',methods=['POST'])
def predict():
    try:
        open_price = float(request.form['open_price'])
        pred= model.predict([[open_price]])[0]
        return render_template('index.html',prediction_text=f'Predicted Close Price:{pred:.2f}')
    except:
        return render_template('index.html',prediction_text="INVALID input.please enter a number.")
    if __name__ == '__main__':
        app.run(debug=True)
    