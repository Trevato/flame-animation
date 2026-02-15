import shutil, math, time


def hsv_to_rgb(h, s, v):
    i = int(h * 6)
    f = h * 6 - i
    p, q, t_ = v * (1 - s), v * (1 - f * s), v * (1 - (1 - f) * s)
    r, g, b = [
        (v, t_, p), (q, v, p), (p, v, t_),
        (p, q, v), (t_, p, v), (v, p, q),
    ][i % 6]
    return int(r * 255), int(g * 255), int(b * 255)


CHARS = " ░▒▓█▓▒░"
cols, rows = shutil.get_terminal_size()

t = 0
try:
    print("\033[?25l\033[2J", end="")
    while True:
        buf = []
        for y in range(rows - 1):
            row = []
            for x in range(cols):
                nx, ny = x / cols, y / rows
                v = (
                    math.sin(nx * 10 + t) * 0.5
                    + math.sin(ny * 8 - t * 1.3) * 0.3
                    + math.sin((nx + ny) * 6 + t * 0.7) * 0.4
                    + math.sin(math.hypot(nx - 0.5, ny - 0.5) * 12 - t * 2) * 0.5
                )
                v = (v + 1.7) / 3.4
                hue = int((nx * 60 + ny * 40 + t * 15) % 360)
                r, g, b = hsv_to_rgb(hue / 360, 0.6 + v * 0.4, 0.3 + v * 0.7)
                ci = int(v * (len(CHARS) - 1))
                row.append(f"\033[38;2;{r};{g};{b}m{CHARS[ci]}")
            buf.append("".join(row))
        print(f"\033[H{chr(10).join(buf)}", end="", flush=True)
        t += 0.07
        time.sleep(0.03)
except KeyboardInterrupt:
    print("\033[?25h\033[0m\033[2J\033[H", end="")
