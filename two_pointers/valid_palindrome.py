def is_valid(str):
     l = 0
     r = len(str) - 1
     while l < r:
        if str[l] != str[r]:
            return False
        l += 1
        r -= 1
     return True    

#Given a string s, return true if the s can be palindrome after deleting at most one character from it.
def is_valid_two(str):
    n = len(str)
    i = 0
    while i < n:
        valid = is_valid(str[0:i] + str[i+1:])
        if valid:
            return True
        i += 1
    return is_valid(str)

def test_is_valid():
    assert is_valid('')
    assert is_valid('a')
    assert is_valid('abba')
    assert not is_valid('abcd')
    assert not is_valid('abcde')
    assert is_valid('racecar')
    assert not is_valid('racecarx')
test_is_valid()

def test_is_valid_two():
    assert is_valid_two('')
    assert is_valid_two('a')
    assert is_valid_two('abba')
    assert is_valid_two('racecar')
    assert is_valid_two('abca')       # remove 'b' or 'c' -> palindrome
    assert is_valid_two('abbca')      # remove 'c' -> abba
    assert not is_valid_two('abcd')   # can't fix with one removal
    assert is_valid_two('cabbac')     # already a palindrome
    assert not is_valid_two('tebbem')  # not fixable with one removal
test_is_valid_two()
print('tests passed')