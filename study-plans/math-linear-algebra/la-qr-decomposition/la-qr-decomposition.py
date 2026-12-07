
import numpy as np

def qr_decompose(A: list) -> dict:
    A = np.asarray(A, dtype=np.float64)

    m, n = A.shape

    # Initialize Q and R
    Q = np.zeros((m, n), dtype=np.float64)
    R = np.zeros((n, n), dtype=np.float64)

    # Modified Gram-Schmidt
    for j in range(n):

        # Start with the j-th original column
        v = A[:, j].copy()

        # Remove projections onto previous Q columns
        for i in range(j):
            R[i, j] = np.dot(Q[:, i], v)
            v -= R[i, j] * Q[:, i]

        # Calculate the diagonal element of R
        R[j, j] = np.linalg.norm(v)

        # Normalize to obtain the next Q column
        Q[:, j] = v / R[j, j]

    return {
        "Q": Q,
        "R": R
    }
