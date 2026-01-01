import pytest
from src.memorystore import MemoryStore

def test_retrieve_prefers_closer_center():
    memory = MemoryStore()
    cov = [[1.0, 0.0], [0.0, 1.0]]

    memory.add_splat([0.0, 0.0], cov, 0.5, {"text": "Food is yummy"})
    memory.add_splat([100.0, 100.0], cov, 0.5, {"text": "Food is yucky"})

    memory_id, best_value, metadata = memory.retrieve([60.0, 60.0])

    assert memory_id is not None
    assert best_value is not None
    assert metadata["text"] == "Food is yummy"

def test_update_last_true():
    memory = MemoryStore()
    cov = [[1.0, 0.0], [0.0, 1.0]]

    memory.add_splat([0.0, 0.0], cov, 0.5, {"text": "Food is yummy"})
    memory.add_splat([100.0, 100.0], cov, 0.5, {"text": "Food is yucky"})

    memory_id, best_value, metadata = memory.retrieve([60.0, 60.0])

    memory.update_last(True)

    for splat in memory.splats:
        if memory_id == splat.memory_id:
            assert splat.opacity == 0.6
            break

def test_update_last_false():
    memory = MemoryStore()
    cov = [[1.0, 0.0], [0.0, 1.0]]

    memory.add_splat([0.0, 0.0], cov, 0.5, {"text": "Food is yummy"})
    memory.add_splat([100.0, 100.0], cov, 0.5, {"text": "Food is yucky"})

    memory_id, best_value, metadata = memory.retrieve([10.0, 10.0])

    memory.update_last(False)

    for splat in memory.splats:
        if memory_id == splat.memory_id:
            assert splat.opacity == 0.4
            break
    