import sys, gzip, numpy as np
from PIL import Image
def fit(g, n):
    best = (0, 0, 0)
    for p in np.arange(4.60, 4.90, 0.002):
        idx = np.round(np.arange(1, n) * p).astype(int) - 1
        idx = idx[idx < len(g)]
        s = g[idx].sum()
        if s > best[0]: best = (s, p, 0)
    return best[1]
def decode(path, cols=160, rows=120):
    im = np.asarray(Image.open(path).convert('L')).astype(float)
    gx = np.abs(np.diff(im, axis=1)).sum(axis=0); gy = np.abs(np.diff(im, axis=0)).sum(axis=1)
    px, py = fit(gx, cols), fit(gy, rows)
    def span(k, p, lim):
        a = int(round(k * p)); b = int(round((k + 1) * p))
        a2, b2 = a + 1, b - 1
        if b2 <= a2: a2, b2 = a, b
        return a2, min(b2, lim)
    xs = [span(k, px, im.shape[1]) for k in range(cols)]; ys = [span(k, py, im.shape[0]) for k in range(rows)]
    def q(v): return min(3, max(0, int(round(v / 85.0))))
    grid = [[im[ys[r][0]:ys[r][1], xs[c][0]:xs[c][1]].mean() for c in range(cols)] for r in range(rows)]
    amb = sum(1 for r in range(1, rows) for c in range(cols) if min(abs(grid[r][c] - l) for l in (0, 85, 170, 255)) > 28)
    cal = [q(v) for v in grid[0][:12]]
    vals = [q(grid[r][c]) for r in range(1, rows) for c in range(cols)]
    out = bytearray()
    for i in range(0, len(vals) - 3, 4): out.append(vals[i] << 6 | vals[i+1] << 4 | vals[i+2] << 2 | vals[i+3])
    return cal, bytes(out), (round(px, 3), round(py, 3), amb)
def unpack(files, total):
    b = b''
    for f in files:
        cal, d, info = decode(f); print(cal == [0,3,0,3,1,2,1,2,0,1,2,3], info); b += d
    return gzip.decompress(b[:total]).decode()
if __name__ == '__main__':
    print(unpack(sys.argv[2:], int(sys.argv[1]))[:300])
