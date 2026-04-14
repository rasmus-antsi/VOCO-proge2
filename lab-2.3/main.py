def is_singleton(factory):
    # `is` kontrollib, kas kaks muutujat viitavad täpselt samale objektile mälus
    return factory() is factory()


# Singleton näide
class Database:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


def create_db():
    return Database()


# Mitte-singleton näide
class User:
    pass


def create_user():
    return User()


if __name__ == "__main__":

    print(is_singleton(create_db))    # True
    print(is_singleton(create_user))  # False
