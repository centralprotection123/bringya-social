"""Minimal QR encoder: byte mode, ECC level M, versions 1-4 (single block). Returns a 2D bool matrix."""

# (version) -> (data codewords, ecc codewords) for ECC level M, single block
SPEC_M = {1: (16, 10), 2: (28, 16), 3: (44, 26), 4: (64, 18 * 2)}  # v4-M is 2 blocks; avoid
ALIGN = {1: [], 2: [6, 18], 3: [6, 22], 4: [6, 26]}


def _gf_tables():
    exp, log = [0] * 512, [0] * 256
    x = 1
    for i in range(255):
        exp[i] = x
        log[x] = i
        x <<= 1
        if x & 0x100:
            x ^= 0x11D
    for i in range(255, 512):
        exp[i] = exp[i - 255]
    return exp, log


EXP, LOG = _gf_tables()


def _mul(a, b):
    return 0 if a == 0 or b == 0 else EXP[LOG[a] + LOG[b]]


def _rs_ecc(data, n):
    gen = [1]
    for i in range(n):
        ng = [0] * (len(gen) + 1)
        for j, g in enumerate(gen):
            ng[j] ^= g
            ng[j + 1] ^= _mul(g, EXP[i])
        gen = ng
    res = [0] * n
    for b in data:
        f = b ^ res[0]
        res = res[1:] + [0]
        for i in range(n):
            res[i] ^= _mul(gen[i + 1], f)
    return res


def encode(text):
    data = text.encode("utf-8")
    ver = next(v for v in (1, 2, 3) if len(data) + 2 <= SPEC_M[v][0])
    ndata, necc = SPEC_M[ver]
    bits = [0, 1, 0, 0] + [int(b) for b in format(len(data), "08b")]
    for byte in data:
        bits += [int(b) for b in format(byte, "08b")]
    cap = ndata * 8
    bits += [0] * min(4, cap - len(bits))
    bits += [0] * (-len(bits) % 8)
    cw = [int("".join(map(str, bits[i:i + 8])), 2) for i in range(0, len(bits), 8)]
    pad = [0xEC, 0x11]
    i = 0
    while len(cw) < ndata:
        cw.append(pad[i % 2]); i += 1
    allcw = cw + _rs_ecc(cw, necc)

    size = 17 + 4 * ver
    m = [[False] * size for _ in range(size)]
    fn = [[False] * size for _ in range(size)]

    def setf(r, c, v):
        m[r][c] = v
        fn[r][c] = True

    for i in range(size):  # timing
        setf(6, i, i % 2 == 0)
        setf(i, 6, i % 2 == 0)
    for (r0, c0) in [(0, 0), (0, size - 7), (size - 7, 0)]:  # finders + separators
        for dr in range(-1, 8):
            for dc in range(-1, 8):
                r, c = r0 + dr, c0 + dc
                if 0 <= r < size and 0 <= c < size:
                    dist = max(abs(dr - 3), abs(dc - 3))
                    setf(r, c, dist != 2 and dist != 4)
    al = ALIGN[ver]
    for r in al:
        for c in al:
            if fn[r][c]:
                continue
            for dr in range(-2, 3):
                for dc in range(-2, 3):
                    setf(r + dr, c + dc, max(abs(dr), abs(dc)) != 1)
    # reserve format areas
    for i in range(9):
        if not fn[8][i]: setf(8, i, False)
        if not fn[i][8]: setf(i, 8, False)
    for i in range(8):
        setf(8, size - 1 - i, False)
        setf(size - 1 - i, 8, False)
    setf(size - 8, 8, True)  # dark module

    # place data
    dbits = []
    for b in allcw:
        dbits += [int(x) for x in format(b, "08b")]
    idx = 0
    right = size - 1
    while right >= 1:
        if right == 6:
            right = 5
        for vert in range(size):
            for j in range(2):
                c = right - j
                upward = ((right + 1) & 2) == 0
                r = size - 1 - vert if upward else vert
                if not fn[r][c] and idx < len(dbits):
                    m[r][c] = bool(dbits[idx]); idx += 1
        right -= 2

    # mask 0 and format bits
    mask = 0
    for r in range(size):
        for c in range(size):
            if not fn[r][c] and (r + c) % 2 == 0:
                m[r][c] = not m[r][c]
    data5 = (0 << 3) | mask  # ECC M = 00
    rem = data5
    for _ in range(10):
        rem = (rem << 1) ^ ((rem >> 9) * 0x537)
    fbits = ((data5 << 10) | rem) ^ 0x5412
    g = lambda i: ((fbits >> i) & 1) == 1
    for i in range(6): m[i][8] = g(i)
    m[7][8] = g(6); m[8][8] = g(7); m[8][7] = g(8)
    for i in range(9, 15): m[8][14 - i] = g(i)
    for i in range(8): m[8][size - 1 - i] = g(i)
    for i in range(8, 15): m[size - 15 + i][8] = g(i)
    m[size - 8][8] = True
    return m


def render(text, module=20, quiet=4, dark=(12, 28, 58), light=(255, 255, 255)):
    from PIL import Image, ImageDraw
    mat = encode(text)
    n = len(mat)
    s = (n + 2 * quiet) * module
    im = Image.new("RGB", (s, s), light)
    d = ImageDraw.Draw(im)
    for r in range(n):
        for c in range(n):
            if mat[r][c]:
                x, y = (c + quiet) * module, (r + quiet) * module
                d.rectangle([x, y, x + module - 1, y + module - 1], fill=dark)
    return im


if __name__ == "__main__":
    import cv2, numpy as np
    im = render("https://muffinpos.com")
    im.save("/home/claude/work/qr_test.png")
    val, pts, _ = cv2.QRCodeDetector().detectAndDecode(cv2.imread("/home/claude/work/qr_test.png"))
    print("decoded:", repr(val))
