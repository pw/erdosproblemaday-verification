# Own graph6 parser/writer and helpers (R159). Not derived from the submitter's code.
import sys
def g6_decode(s):
    s = s.strip()
    data = [ord(c) - 63 for c in s]
    assert all(0 <= d < 64 for d in data), "bad char"
    if data[0] < 63:
        n = data[0]; pos = 1
    elif data[1] < 63:
        n = (data[1] << 12) | (data[2] << 6) | data[3]; pos = 4
    else:
        raise ValueError("n too large")
    bits = []
    for d in data[pos:]:
        for k in range(5, -1, -1):
            bits.append((d >> k) & 1)
    need = n * (n - 1) // 2
    assert len(bits) >= need and len(bits) - need < 6, ("length", len(bits), need)
    assert not any(bits[need:]), "nonzero padding"
    A = [[0] * n for _ in range(n)]
    t = 0
    for j in range(1, n):
        for i in range(j):
            if bits[t]:
                A[i][j] = A[j][i] = 1
            t += 1
    return A
def g6_encode(A):
    n = len(A)
    out = [chr(n + 63)] if n < 63 else ['~', chr((n >> 12) + 63), chr(((n >> 6) & 63) + 63), chr((n & 63) + 63)]
    bits = [A[i][j] for j in range(1, n) for i in range(j)]
    while len(bits) % 6: bits.append(0)
    for k in range(0, len(bits), 6):
        v = 0
        for b in bits[k:k+6]: v = (v << 1) | b
        out.append(chr(v + 63))
    return ''.join(out)
def read_txt(path):
    rows = [list(map(int, l.split())) for l in open(path) if l.strip()]
    return rows
def write_mat(A, path):
    with open(path, 'w') as f:
        f.write(f"{len(A)}\n")
        for r in A: f.write(''.join(map(str, r)) + "\n")
