from abc import ABC, abstractmethod
from collections.abc import Iterator


class CricketDataProvider(ABC):

    @abstractmethod
    def get_matches(self) -> Iterator[dict]:
        pass