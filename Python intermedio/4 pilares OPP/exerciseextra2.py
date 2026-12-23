from abc import ABC, abstractmethod

class User(ABC):

    def __init__(self, name):
        self.name = name


        @abstractmethod

        def get_role(self):
            pass

        @abstractmethod

        def has_permission(self, permission):
            return True

class AdminUser(User):
    def get_role(self):
        return "Admin"

    def has_permission(self, permission):
        return True

class RegularUser(User):
        def get_role(self):
            return "Regular User"

        def has_permission(self, permission):
            return permission == "read"


def main():
    user1 = AdminUser("Carlos")
    user2 = RegularUser("Andrea")

    print(user1.name, user1.get_role())
    print(user2.name, user2.get_role())

    print(user1.has_permission("delete"))
    print(user2.has_permission("delete"))


if __name__ == "__main__":
    main()

