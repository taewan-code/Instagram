import math
IMG = "/home/claude/toon/ep14/b/oneulmom_14_rawD.png"
DUR = 6.0
S = math.sin; P = math.pi

def bump(t, period, phase=0.0, width=0.45):
    """0→1→0 한 번씩 (주기 period, 앞쪽 width 비율 동안)."""
    u = ((t + phase) % period) / period
    return math.sin(P * u / width) if u < width else 0.0

def spoon(t):
    b = bump(t, 1.6, 0.0)
    return (-7 * b, -12 * b, -4 * b, 1, 1)

def head(t):
    b = bump(t, 1.6, -0.15)
    chew = abs(S(2 * P * 2.4 * t))
    return (0, 2.5 * chew - 3 * b, 1.4 * S(2 * P * 0.45 * t) - 1.5 * b, 1, 1)

def bowl(t):
    return (0, 2 * S(2 * P * 0.8 * t), 0, 1, 1)

def kid(phase):
    def m(t):
        h = abs(S(2 * P * 1.7 * t + phase))
        return (0, -6 * h, 1.2 * S(2 * P * 0.85 * t + phase), 1, 1 + 0.02 * h)
    return m

def bang(phase):
    def m(t):
        s = 1 + 0.18 * abs(S(2 * P * 1.7 * t + phase))
        return (0, -4 * abs(S(2 * P * 1.7 * t + phase)), 0, s, s)
    return m

PARTS = [
    dict(box=(290, 985, 610, 1372), pivot=(450, 1372), feather=22, motion=kid(1.3)),       # 은이(노랑)
    dict(box=(355, 785, 645, 1080), pivot=(500, 1080), feather=22, motion=kid(0.0)),       # 준이(민트)
    dict(box=(318, 940, 392, 1008), pivot=(355, 975), feather=8, shape="rect", motion=bang(1.3)),
    dict(box=(372, 686, 458, 764), pivot=(415, 725), feather=8, shape="rect", motion=bang(0.0)),
    dict(box=(712, 548, 874, 660), pivot=(792, 655), feather=16, motion=bowl),             # 그릇 손
    dict(box=(575, 230, 912, 556), pivot=(730, 556), feather=26, motion=head),             # 머리
    dict(box=(786, 436, 958, 590), pivot=(905, 590), feather=16, motion=spoon),            # 숟가락 손
]
FX = [
    dict(kind="puff", t=(2.3, 3.4), xy=(560, 455), drift=(-70, -35)),
    dict(kind="crumb", t=(0.55, 1.15), every=1.6, xy=(858, 505), dx=5),
    dict(kind="crumb", t=(0.75, 1.35), every=1.6, xy=(872, 500), dx=-4),
]
