from typing import List, Dict, Any
import math
from src.splat import Splat
class MemoryStore():
    def __init__(self):
        self.splats = {}
        self.time = 1
        self.last_retrieved = None
        self.last_query = None

    def add_splat(self, center: List[float], covariance: List[List[float]], opacity: float, metadata : Dict[str, Any]):
        splatNew = Splat(center, covariance, opacity, self.time, metadata)
        self.splats[splatNew.memory_id] = splatNew
        self.time += 1
    
    def remove_splat(self, memory_id):
        self.splats.pop(memory_id, None)

    def retrieve(self, query: List[float]):
        if not self.splats:
            return None, None, None

        best_splat = max(
            self.splats.values(),
            key=lambda s: s.score(query)
        )

        self.last_retrieved = best_splat.memory_id
        self.last_query = query
        return best_splat.memory_id, best_splat.score(query), best_splat.metadata

    def update_last(self, feedback: bool):
        if self.last_retrieved is None:
            return

        splat = self.splats.get(self.last_retrieved)
        if splat is None:
            return

        if feedback:
            splat.reward()
        else:
            splat.punish(self.last_query)

        self.last_retrieved = None
        self.last_query = None