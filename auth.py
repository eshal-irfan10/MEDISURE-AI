from database import create_user, login_user

def signup(name, email, password):
    return create_user(name, email, password)

def login(email, password):
    return login_user(email, password)