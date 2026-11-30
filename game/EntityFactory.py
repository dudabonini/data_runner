from game.Background import Background
from game.Crystal import Crystal
from game.Drone import Drone
from game.const import WIN_HEIGHT, WIN_WIDTH
import random
from game.Laser import Laser


class EntityFactory:

    @staticmethod
    def get_entity(entity_name: str, position=(0, 0)):
        match entity_name:
            case 'fase1' | 'fase2':
                total = 10 if entity_name == 'fase1' else 9
                lista = []
                for i in range(1, total + 1):
                    lista.append(Background(f'{entity_name}_{i}', position))
                    lista.append(Background(f'{entity_name}_{i}', (WIN_WIDTH, position[1])))
                return lista
            case 'drone':
                return Drone('drone', (10, WIN_HEIGHT / 2))
            case 'laser':
                return Laser('laser', (WIN_WIDTH + random.randint(0, 200), random.randint(20, WIN_HEIGHT - 20)))
            case 'Crystal':
                return Crystal('Crystal', (WIN_WIDTH + 100, random.randint(20, WIN_HEIGHT - 20)))