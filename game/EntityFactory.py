from game.Background import Background
from game.const import WIN_WIDTH


class EntityFactory:

    @staticmethod
    def get_entity(entity_name: str, position=(0, 0)):
        match entity_name:
            case 'fase1':
                list_1 = []
                for i in range(1, 11):
                    list_1.append(Background(f'fase1_{i}', position))
                    list_1.append(Background(f'fase1_{i}', (WIN_WIDTH, position[1])))
                return list_1