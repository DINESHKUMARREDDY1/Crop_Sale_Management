from utils.storage import load_data
from utils.exceptions import AuthenticationError, UserNotFoundError

USERS_FILE = "data/users.json"

def login(username, password):
    """Authenticate a user by username & password"""
    users = load_data(USERS_FILE)
    for user in users:
        if user["name"] == username:
            if user["password"] == password:
                return user
            else:
                raise AuthenticationError("Invalid password!")
    raise UserNotFoundError("User not found!")
