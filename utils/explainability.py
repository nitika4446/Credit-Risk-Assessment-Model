import shap

def shap_explainer(model, X):

    explainer = shap.TreeExplainer(model)

    shap_values = explainer.shap_values(X)

    return shap_values