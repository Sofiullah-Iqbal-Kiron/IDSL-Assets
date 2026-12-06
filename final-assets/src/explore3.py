"""A-direction fixes: avoid the two-overlapping-squares (copy icon) silhouette."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import circle_path, fillet_path, rot180, svg_doc  # noqa: E402
from explore import write  # noqa: E402


def core_variant(x0=20, size=216, t=50, g=16, r_out=14, centre="dot", arm=1.0, closed=False, r_c=8):
    c = size - 2 * t - 2 * g
    X = [x0, x0 + t, x0 + t + g, x0 + t + g + c, x0 + t + 2 * g + c, x0 + size]
    reach = X[1] + (X[3] - X[1]) * arm          # how far each arm runs
    end = X[5] if closed else reach
    a = [(X[0], X[0]), (end, X[0]), (end, X[1]), (X[1], X[1]), (X[1], reach), (X[0], reach)]
    radii = [r_out, r_out if closed else 0, 0, 0, 0, 0]
    parts = [("a", fillet_path(a, radii)), ("b", fillet_path(rot180(a), radii))]
    m = 128
    if centre == "dot":
        parts.append(("c", circle_path(m, m, c / 2 + 3)))
    elif centre == "diamond":
        k = c / 2 + 10
        parts.append(("c", fillet_path([(m, m - k), (m + k, m), (m, m + k), (m - k, m)], 8)))
    else:
        parts.append(("c", fillet_path([(X[2], X[2]), (X[3], X[2]), (X[3], X[3]), (X[2], X[3])], r_c)))
    return parts


if __name__ == "__main__":
    out = sys.argv[1]
    write(out, "a4-core-dot", core_variant(centre="dot"))
    write(out, "a5-core-diamond", core_variant(centre="diamond"))
    write(out, "a6-core-short", core_variant(centre="square", arm=0.72))
    write(out, "a7-core-short-dot", core_variant(centre="dot", arm=0.72))
    write(out, "a8-closed-big", core_variant(t=40, g=16, centre="square", closed=True, r_out=24))
    print("ok")
