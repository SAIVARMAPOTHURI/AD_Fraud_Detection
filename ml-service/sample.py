import pickle

with open("xgboost_hybrid_model.pkl", "rb") as f:
    model = pickle.load(f)

# If you previously did: model.feature_names = list(X_train.columns)
print("Features used for training:", model.feature_names)
