import json

from pathlib import Path
from collections.abc import Iterator

from app.providers.base import CricketDataProvider


class CricsheetProvider(CricketDataProvider):

    def __init__(self, data_path: str):
        self.data_path = Path(data_path)

    def get_matches(self) -> Iterator[dict]:

        if not self.data_path.is_dir():
            raise FileNotFoundError(
                f"Dataset not found: {self.data_path}"
            )

        for file_path in sorted(
            self.data_path.glob("*.json")
        ):
            with file_path.open(
                "r", encoding="utf-8"
            ) as file:

                match = json.load(file)
                match["match_id"] = file_path.stem

                yield match