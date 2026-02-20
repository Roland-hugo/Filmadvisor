from dataclasses import dataclass
from typing import List

@dataclass
class Film:
    id: int
    title: str
    release_date: str
    vote_average: float
    popularity: float
    budget: int
    revenue: int
    runtime: int
    genres: List[int]
