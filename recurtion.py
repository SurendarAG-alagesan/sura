def hello(w):
    if w == 0:
        return

    print(w)
    hello(w - 1)

hello(10)


def gs(s):
    if s == 1:
        return 1

    return s * gs(s - 1)

print(gs(10))

def rs(d):
    if d == 10:
        return 10

    return d * rs(d + 1)

print(rs(1))