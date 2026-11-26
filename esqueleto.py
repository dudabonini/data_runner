from abc import ABC, abstractmethod
import pygame


class Entity(ABC):
    def __init__(self):
        pass

    @abstractmethod
    def move(self):
        pass


class Drone(Entity):
    def __init__(self):
        pass

    def move(self):
        pass


class Laser(Entity):
    def __init__(self):
        pass

    def move(self):
        pass


class Crystal(Entity):
    def __init__(self):
        pass

    def move(self):
        pass


class Background(Entity):
    def __init__(self):
        pass

    def move(self):
        pass


class EntityFactory:
    def get_entity(self):
        pass


class Level:
    def __init__(self):
        pass

    def run(self):
        pass


class Menu:
    def __init__(self):
        pass

    def run(self):
        pass


class Game:
    def __init__(self):
        pass

    def run(self):
        pass
