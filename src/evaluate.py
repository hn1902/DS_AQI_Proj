from sklearn.metrics import accuracy_score
from sklearn.model_selection import cross_val_score,KFold
def evaluate_model(model,X_test,Y_test):
    Y_pred = model.predict(X_test)
    print("Accuracy: ", accuracy_score(Y_test,Y_pred))

