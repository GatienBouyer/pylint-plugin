def test():
    if True:
        return 5
    return 5  # [non-unique-returns]

def test():
    value = 5
    if True:
        return value
    return value

def test():
    if True:
        return 1
    return 5

