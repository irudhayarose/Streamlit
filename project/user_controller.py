from user_model import get_user, add_user

def login_controller(username, password):
    return get_user(username, password)

def add_user_controller(username, password):
    if username.strip() and password.strip():
        add_user(username, password)
        return True
    return False