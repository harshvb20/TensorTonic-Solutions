
import numpy as np

def pseudoinverse(A: list) -> np.ndarray:
    A = np.asarray(A, dtype=np.float64)

    # Compute reduced SVD
    U, s, Vh = np.linalg.svd(A, full_matrices=False)

    # Calculate reciprocal singular values
    # Values <= tolerance become zero
    s_inv = np.zeros_like(s)
    mask = s > 1e-9
    s_inv[mask] = 1.0 / s[mask]

    # Construct Sigma+
    Sigma_plus = np.diag(s_inv)

    # A+ = V @ Sigma+ @ U.T
    A_plus = Vh.T @ Sigma_plus @ U.T

    return A_plus
