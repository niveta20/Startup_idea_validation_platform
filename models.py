from abc import ABC, abstractmethod

class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

class Startup_idea:
    def __init__(self, title, description, category):
        self.title = title
        self.description = description
        self.category = category

class ScoringStrategy(ABC):
    @abstractmethod
    def calculate(self, answers):
        pass

    @abstractmethod
    def get_name(self):
        pass
            