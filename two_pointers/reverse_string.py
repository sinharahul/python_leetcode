def reverse(str):
    l = 0
    r = len(str) - 1
    while l < r:
        temp = str[l]
        str[l] = str[r]
        str[r] = temp
        l += 1
        r -= 1
    return str

def test_reverse():
    s = list('hello')
    reverse(s)
    assert s == list('olleh')

    s = list('abcd')
    reverse(s)
    assert s == list('dcba')

    s = list('a')
    reverse(s)
    assert s == list('a')

    s = list('')
    reverse(s)
    assert s == list('')

    s = list('ab')
    reverse(s)
    assert s == list('ba')

test_reverse()
print('tests passed')
