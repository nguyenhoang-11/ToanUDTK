import numpy as np
import copy


# ==================== HELPER ====================

def _copy_matrix(A):
    return [row[:] for row in A]

def _identity(n):
    return [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]

def _mat_vec(M, v):
    n = len(M)
    return [sum(M[i][j] * v[j] for j in range(n)) for i in range(n)]

def _swap_rows(M, i, j):
    M[i], M[j] = M[j], M[i]

def _dot(u, v):
    return sum(u[k] * v[k] for k in range(len(u)))

def _norm(v):
    return sum(x**2 for x in v) ** 0.5

def _scale(v, s):
    return [x * s for x in v]

def _sub(u, v):
    return [u[k] - v[k] for k in range(len(u))]

def _col(M, j):
    return [M[i][j] for i in range(len(M))]

def _set_col(M, j, v):
    for i in range(len(M)):
        M[i][j] = v[i]


# ==================== LU DECOMPOSITION ====================

def lu_decomposition(A):
    """
    Phân rã PA = LU với partial pivoting.
    Đầu vào: A (list of lists, n×n)
    Đầu ra: P, L, U (list of lists)
    """
    n = len(A)
    U = _copy_matrix(A)
    L = _identity(n)
    P = _identity(n)

    for k in range(n):
        # Partial pivoting: tìm hàng có |U[i][k]| lớn nhất
        max_val = abs(U[k][k])
        max_row = k
        for i in range(k + 1, n):
            if abs(U[i][k]) > max_val:
                max_val = abs(U[i][k])
                max_row = i

        if max_row != k:
            _swap_rows(U, k, max_row)
            _swap_rows(P, k, max_row)
            # Chỉ swap phần đã tính của L (cột 0..k-1)
            for j in range(k):
                L[k][j], L[max_row][j] = L[max_row][j], L[k][j]

        # Kiểm tra pivot
        if abs(U[k][k]) < 1e-12:
            raise ValueError(f"Ma trận suy biến tại cột {k}, không thể phân rã LU.")

        # Tính nhân tử và khử
        for i in range(k + 1, n):
            L[i][k] = U[i][k] / U[k][k]
            for j in range(k, n):
                U[i][j] -= L[i][k] * U[k][j]

    return P, L, U


def forward_substitution(L, b):
    """
    Giải Ly = b (L tam giác dưới, đường chéo = 1).
    Đầu vào: L (list of lists), b (list)
    Đầu ra: y (list)
    """
    n = len(b)
    y = [0.0] * n
    for i in range(n):
        y[i] = b[i] - sum(L[i][j] * y[j] for j in range(i))
    return y


def back_substitution(U, c):
    """
    Giải Ux = c (U tam giác trên).
    Đầu vào: U (list of lists), c (list)
    Đầu ra: x (list)
    """
    n = len(c)
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        if abs(U[i][i]) < 1e-12:
            raise ValueError(f"Pivot bằng 0 tại hàng {i}.")
        x[i] = (c[i] - sum(U[i][j] * x[j] for j in range(i + 1, n))) / U[i][i]
    return x


def lu_solve(P, L, U, b):
    """
    Giải Ax = b dùng phân rã PA = LU.
    Bước 1: Ly = Pb  (forward substitution)
    Bước 2: Ux = y  (back substitution)
    """
    # Tính Pb
    Pb = _mat_vec(P, b)
    # Giải Ly = Pb
    y = forward_substitution(L, Pb)
    # Giải Ux = y
    x = back_substitution(U, y)
    return x


def verify_lu(A, P, L, U):
    """
    Kiểm chứng PA = LU bằng NumPy.
    In kết quả so sánh và trả về True nếu đúng.
    """
    A_np = np.array(A)
    P_np = np.array(P)
    L_np = np.array(L)
    U_np = np.array(U)

    PA   = P_np @ A_np
    LU   = L_np @ U_np
    diff = np.max(np.abs(PA - LU))

    print(f"[LU] max|PA - LU| = {diff:.2e}")
    ok = diff < 1e-9
    print(f"[LU] Verify PA = LU: {'PASS' if ok else 'FAIL'}")
    return ok


# ==================== QR DECOMPOSITION ====================

def qr_decomposition(A):
    """
    Phân rã A = QR dùng Modified Gram-Schmidt.
    Đầu vào: A (list of lists, m×n, m >= n)
    Đầu ra: Q (m×n), R (n×n)
    """
    m = len(A)
    n = len(A[0])

    # Sao chép các cột của A vào danh sách vector
    V = [_col(A, j) for j in range(n)]

    Q_cols = []
    R = [[0.0] * n for _ in range(n)]

    for k in range(n):
        v = V[k][:]

        # Trừ các thành phần chiếu lên q_0..q_{k-1}
        for j in range(k):
            R[j][k] = _dot(Q_cols[j], v)
            v = _sub(v, _scale(Q_cols[j], R[j][k]))

        R[k][k] = _norm(v)
        if R[k][k] < 1e-12:
            raise ValueError(f"Cột {k} phụ thuộc tuyến tính, không thể phân rã QR.")

        Q_cols.append(_scale(v, 1.0 / R[k][k]))

    # Ghép các cột thành ma trận Q (m×n)
    Q = [[Q_cols[j][i] for j in range(n)] for i in range(m)]

    return Q, R


def qr_solve(Q, R, b):
    """
    Giải Ax = b dùng phân rã A = QR.
    x = R⁻¹ (Q^T b)
    """
    n = len(R)
    # Tính Q^T b
    Qt_b = [_dot(_col(Q, j), b) for j in range(n)]
    # Giải Rx = Q^T b (back substitution)
    x = back_substitution(R, Qt_b)
    return x


def verify_qr(A, Q, R):
    """
    Kiểm chứng A = QR và Q^T Q = I bằng NumPy.
    """
    A_np = np.array(A)
    Q_np = np.array(Q)
    R_np = np.array(R)

    diff_A  = np.max(np.abs(A_np - Q_np @ R_np))
    diff_I  = np.max(np.abs(Q_np.T @ Q_np - np.eye(Q_np.shape[1])))

    print(f"[QR] max|A - QR|      = {diff_A:.2e}")
    print(f"[QR] max|Q^T Q - I|   = {diff_I:.2e}")
    ok = diff_A < 1e-9 and diff_I < 1e-9
    print(f"[QR] Verify A = QR: {'PASS' if ok else 'FAIL'}")
    return ok
