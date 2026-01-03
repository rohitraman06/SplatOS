# demo/contours_only.py
from src.memorystore import MemoryStore
import matplotlib.pyplot as plt
import numpy as np


def ellipse_from_precision(Lambda, c=1.0, num=300):
    """
    Returns points on the contour x^T Lambda x = c
    """
    Sigma = np.linalg.inv(Lambda)
    vals, vecs = np.linalg.eigh(Sigma)

    axes = np.sqrt(c * np.maximum(vals, 1e-12))
    theta = np.linspace(0, 2 * np.pi, num)

    circle = np.vstack([np.cos(theta), np.sin(theta)])
    ellipse = vecs @ (axes[:, None] * circle)
    return ellipse.T


if __name__ == "__main__":
    T = 40
    QUERY = np.array([5.0, 5.0])
    CENTER = np.array([0.0, 0.0])

    memory = MemoryStore()
    cov = [[1.0, 0.0], [0.0, 1.0]]
    memory.add_splat(CENTER.tolist(), cov, 0.8, {"solution": "F1"})

    # timesteps at which we snapshot the contour
    snapshot_steps = [0, 1, 2, 5, 10, 20, 39]
    contours = []

    for t in range(T):
        memory.retrieve(QUERY.tolist())
        memory.update_last(False)  # always punish

        if t in snapshot_steps:
            splat = list(memory.splats.values())[0]

            Lambda = np.array(splat.covariance_inverse)
            pts = ellipse_from_precision(Lambda, c=1.0)
            contours.append((t, pts))

    # ---- plot only contours ----
    plt.figure(figsize=(6, 6))
    plt.scatter(*QUERY, marker="x", s=80, label="Query")
    plt.scatter(*CENTER, marker="o", s=60, label="Center")

    for t, pts in contours:
        plt.plot(pts[:, 0], pts[:, 1], label=f"t={t}")

    plt.gca().set_aspect("equal", adjustable="box")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Gaussian Splat Contours Shrinking Over Time")
    plt.legend()
    plt.show()
