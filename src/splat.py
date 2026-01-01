import uuid
from typing import List, Dict, Any
import numpy as np
import math
class Splat():
    def __init__ (self, center: List[float], covariance: List[List[float]], opacity: float, depth: int, metadata : Dict[str, Any]):
        self.center = center
        self.covariance = covariance
        self.opacity = opacity
        self.depth = depth
        self.metadata: Dict[str, Any] = metadata
        self.memory_id = uuid.uuid4()
        self.covariance_inverse = np.linalg.inv(np.array(self.covariance))

    def score(self, query: List[float]):
        distance_vector = np.array(query) - np.array(self.center)
        q = float(distance_vector.T @ self.covariance_inverse @ distance_vector)
        return self.opacity * math.exp(-0.5 * q)
    
    def reward(self):
        self.opacity = min(1.0, float(self.opacity + 0.1))

    def punish(self):
        self.opacity = max(0.0, float(self.opacity - 0.1))
    

    