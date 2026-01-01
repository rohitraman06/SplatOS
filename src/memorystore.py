from typing import List, Dict, Any
import math
from splat import Splat
class MemoryStore():
    def __init__(self):
        self.splats = []
        self.time = 1
        self.last_retrieved = -1

    def add_splat(self, center: List[float], covariance: List[List[float]], opacity: float, metadata : Dict[str, Any]):
        splatNew = Splat(center, covariance, opacity, self.time, metadata)
        self.splats.append(splatNew)
        self.time += 1
    
    def remove_splat(self, memory_id):
        index = -1
        for i in range(len(self.splats)):
            if self.splats[i].memory_id == memory_id:
                index = i
                break
        if index == -1:
            return
        else:
            self.splats.pop(index)

    def retrieve(self, query: List[float]):
        best_value, best_splat = float('-inf'), None
        if not self.splats:
            return None, None, None
        for splat in self.splats:
            s = splat.score(query)
            if s > best_value:
                best_value = s
                best_splat = splat
        self.last_retrieved = best_splat.memory_id
        if not best_splat:
            return None, None, None
        return best_splat.memory_id, best_value, best_splat.metadata

    def update_last(self, feedback: bool):
        if self.last_retrieved == -1:
            return
        matching_splat = None
        for splat in self.splats:
            if splat.memory_id == self.last_retrieved:
                matching_splat = splat
                break
        if matching_splat is None: 
            return
        elif feedback:
            matching_splat.reward()
        else:
            matching_splat.punish()
            

    


        
