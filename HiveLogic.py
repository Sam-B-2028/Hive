from abc import ABC, abstractmethod

class bug(ABC):
    #I'm going to try treating it the above variable as below, and I'll change it later if I keep it
    def __init__(self,player:int,above):
        super().__init__()
        self.player: int = player
        self.above = above
    # @abstractmethod
    # def move_bug(self)->bool:
    #     pass
class ant(bug):
    def __init__(self, player, above):
        super().__init__(player, above)
class grasshopper(bug):
    def __init__(self, player, above):
        super().__init__(player, above)
class queen(bug):
    def __init__(self, player, above):
        super().__init__(player, above)
    def move_bug(self)->bool:
        pass
class beetle(bug):
    def __init__(self, player, above):
        super().__init__(player, above)
class spider(bug):
    def __init__(self, player, above):
        super().__init__(player, above)
class mosquito(bug):
    def __init__(self, player, above):
        super().__init__(player, above)
class ladybug(bug):
    def __init__(self, player, above):
        super().__init__(player, above)