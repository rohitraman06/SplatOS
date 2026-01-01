from src.memorystore import MemoryStore
import matplotlib.pyplot as plt
import random

if __name__ == "__main__":
    T = 100
    QUERY = [0.0, 0.0]

    memory = MemoryStore()
    cov = [[1.0, 0.0], [0.0, 1.0]]
    memory.add_splat([0.0, 0.0], cov, 0.5, {"solution": "F1"})
    memory.add_splat([0.0, 0.0], cov, 0.5, {"solution": "F2"})

    timestamp = list(range(T))
    f1 = []
    f2 = []
    called = []
    bool_values = []

    for i in range(T):
        memory_id, best_value, metadata = memory.retrieve(QUERY)
        if memory_id is None:
            break

        called.append(metadata["solution"])

        for splat in memory.splats:
            if splat.metadata["solution"] == "F1":
                f1.append(splat.opacity)
            else:
                f2.append(splat.opacity)

        condition = random.choice([True, False])
        memory.update_last(condition)
        bool_values.append(condition)

    called_numeric = [0 if c == "F1" else 1 for c in called]
    feedback_numeric = [1 if b else 0 for b in bool_values]

    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, sharex=True)

    # Opacity plot
    ax1.plot(timestamp[:len(f1)], f1, label="F1 opacity")
    ax1.plot(timestamp[:len(f2)], f2, label="F2 opacity")
    ax1.set_ylabel("Opacity")
    ax1.legend()
    ax1.set_title("Opacity evolution, chosen action, and feedback")

    # Chosen action plot
    ax2.step(timestamp[:len(called_numeric)], called_numeric, where="post")
    ax2.set_yticks([0, 1])
    ax2.set_yticklabels(["F1", "F2"])
    ax2.set_ylabel("Chosen solution")

    # Feedback plot
    ax3.step(timestamp[:len(feedback_numeric)], feedback_numeric, where="post")
    ax3.set_yticks([0, 1])
    ax3.set_yticklabels(["False", "True"])
    ax3.set_xlabel("Timestamp")
    ax3.set_ylabel("Feedback")

    plt.show()

