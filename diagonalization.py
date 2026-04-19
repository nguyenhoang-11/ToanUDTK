import numpy as np
from decomposition import lu_decomposition, lu_solve


# ==================== DIAGONALIZATION ====================

def diagonalize(A):
    """
    Chéo hóa ma trận A: A = P D P^{-1}.
    Dùng NumPy để tính trị riêng và vector riêng (được phép kiểm chứng).
    Đầu vào: A (list of lists, n×n)
    Đầu ra:
        eigenvalues  — list các trị riêng (có thể phức)
        P            — ma trận các vector riêng (theo cột)
        D            — ma trận đường chéo các trị riêng
        P_inv        — nghịch đảo của P
        is_diag      — True nếu A chéo hóa được
    """
    A_np = np.array(A, dtype=float)
    eigenvalues, P_np = np.linalg.eig(A_np)

    n = len(eigenvalues)

    # Kiểm tra n vector riêng độc lập tuyến tính
    rank = np.linalg.matrix_rank(P_np)
    is_diag = (rank == n)

    if not is_diag:
        print("[Diag] Matrix is NOT diagonalizable (not enough independent eigenvectors).")
        return eigenvalues, None, None, None, False

    D_np    = np.diag(eigenvalues)
    P_inv   = np.linalg.inv(P_np)

    # Chuyển về list of lists (giữ kiểu float/complex)
    eigenvalues_list = eigenvalues.tolist()
    P_list    = P_np.tolist()
    D_list    = D_np.tolist()
    P_inv_list = P_inv.tolist()

    return eigenvalues_list, P_list, D_list, P_inv_list, True


def verify_diagonalization(A, P, D, P_inv):
    """
    Kiểm chứng A = P D P^{-1}.
    """
    A_np    = np.array(A,     dtype=complex)
    P_np    = np.array(P,     dtype=complex)
    D_np    = np.array(D,     dtype=complex)
    Pinv_np = np.array(P_inv, dtype=complex)

    A_reconstructed = P_np @ D_np @ Pinv_np
    diff = np.max(np.abs(A_np - A_reconstructed))

    print(f"[Diag] max|A - PDP^{{-1}}| = {diff:.2e}")
    ok = diff < 1e-9
    print(f"[Diag] Verify A = PDP^{{-1}}: {'PASS' if ok else 'FAIL'}")
    return ok


def print_diagonalization(eigenvalues, P, D, P_inv):
    """In ket qua cheo hoa."""
    np.set_printoptions(precision=4, suppress=True)
    print("Eigenvalues:")
    for i, lam in enumerate(eigenvalues):
        print(f"  lam_{i+1} = {lam:.4f}")
    print("\nP (eigenvectors as columns):")
    print(np.array(P))
    print("\nD (diagonal):")
    print(np.array(D))
    print("\nP^{-1}:")
    print(np.array(P_inv))
