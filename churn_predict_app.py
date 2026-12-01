import pickle
from flask import Flask, jsonify, request
from churn_predict_service import predict_single

app = Flask('churn-predict')

# Cargo el dv y el modelo UNA vez, al arrancar el servidor
with open('models/churn-model.pck', 'rb') as f:
    dv, model = pickle.load(f)

@app.route('/predict', methods=['POST'])
def predict():
    customer = request.get_json()                          # JSON recibido → diccionario
    churn, probability = predict_single(customer, dv, model)
    result = {
        'churn': bool(churn),
        'churn_probability': float(probability)
    }
    return jsonify(result)                                 # diccionario → JSON de respuesta

if __name__ == '__main__':
    app.run(debug=True, port=8000)