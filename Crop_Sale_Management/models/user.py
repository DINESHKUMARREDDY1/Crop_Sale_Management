class User:
    def __init__(self, user_id, name, role, password):
        self.user_id = user_id
        self.name = name
        self.role = role
        self.password = password   # (Note: In real apps use hashing)

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
            "role": self.role,
            "password": self.password
        }

    def __repr__(self):
        return f"<{self.role}: {self.name}>"


class Farmer(User):
    def __init__(self, user_id, name, password):
        super().__init__(user_id, name, "Farmer", password)


class Management(User):
    def __init__(self, user_id, name, password):
        super().__init__(user_id, name, "Management", password)


class Customer(User):
    def __init__(self, user_id, name, password):
        super().__init__(user_id, name, "Customer", password)

