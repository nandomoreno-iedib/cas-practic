def predict_single(customer, dv, model):
    # customer es un diccionario con los datos de UN cliente
    x = dv.transform([customer])              # one-hot (lista con un solo diccionario)
    y_pred = model.predict_proba(x)[:, 1]     # probabilidad de que se vaya
    return (y_pred[0] >= 0.5, y_pred[0])      # (¿se va?, probabilidad)