import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    A = np.asarray(A, dtype=np.float64)

    n = A.shape[0]

    # Construct augmented matrix [A | I]
    augmented = np.concatenate((A, np.eye(n)), axis=1)

    for col in range(n):

        # Find the row with the largest absolute pivot
        pivot_row = col + np.argmax(
            np.abs(augmented[col:, col])
        )

        # Check whether the pivot is effectively zero
        if abs(augmented[pivot_row, col]) < 1e-12:
            return None

        # Swap rows (partial pivoting)
        augmented[[col, pivot_row]] = augmented[[pivot_row, col]]

        # Normalize pivot row
        augmented[col] /= augmented[col, col]

        # Eliminate this column from all other rows
        for row in range(n):
            if row != col:
                factor = augmented[row, col]
                augmented[row] -= factor * augmented[col]

    # Extract inverse from the right half
    return augmented[:, n:]
