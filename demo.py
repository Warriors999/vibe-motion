"""Print the bilingual shot list and validate its timing. Python 3.8+."""
from fractions import Fraction
import sys

shots = [
    (0, 1, 2.5, "滤去杂音 / Filter the noise"),
    (2.5, 3.5, 5.5, "听见细节 / Hear the detail"),
    (5.5, 6.5, 8, "静频 / Quiet Signal"),
]


def timeline(fps):
    if fps <= 0:
        raise ValueError("fps must be positive")
    last = 0
    for start, ready, end, title in shots:
        a, b, c = (round(Fraction(t) * fps) for t in (start, ready, end))
        if a != last or not a <= b < c or (c - b) * 2 < 3 * fps:
            raise ValueError(f"Check timing for {title}")
        print(f"[{a}, {c})  {title}  |  阅读 / hold [{b}, {c})")
        last = c
    if last != 8 * fps:
        raise ValueError("Expected 8 seconds")
    print(f"{last} 帧 / frames · {fps} fps · 8 s")


if __name__ == "__main__":
    try:
        timeline(int(sys.argv[1]) if len(sys.argv) > 1 else 60)
    except ValueError as error:
        sys.exit(str(error))
