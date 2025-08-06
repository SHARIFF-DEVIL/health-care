import pandas as pd

def load_users():
    return pd.read_csv("data/users.csv")

def authenticate(username, password):
    users = load_users()
    user = users[(users['username'] == username) & (users['password'] == password)]
    if not user.empty:
        return user.iloc[0].to_dict()
    return None
