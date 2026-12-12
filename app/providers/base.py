from abc import ABC, abstractmethod


class CricketDataProvider(ABC):

    @abstractmethod
    async def get_player_profile(self, player_id):
        pass

    @abstractmethod
    async def get_player_stats(self, player_id):
        pass