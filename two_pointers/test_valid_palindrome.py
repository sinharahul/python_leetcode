import pytest
from valid_palindrome import is_valid, is_valid_two


class TestIsValid:
    """Test cases for the is_valid palindrome checker function."""

    def test_empty_string(self):
        """Empty string is a palindrome."""
        assert is_valid('')

    def test_single_character(self):
        """Single character is a palindrome."""
        assert is_valid('a')
        assert is_valid('z')
        assert is_valid('1')

    def test_two_same_characters(self):
        """Two identical characters form a palindrome."""
        assert is_valid('aa')
        assert is_valid('bb')

    def test_two_different_characters(self):
        """Two different characters are not a palindrome."""
        assert not is_valid('ab')
        assert not is_valid('xy')

    def test_even_length_palindromes(self):
        """Test even-length valid palindromes."""
        assert is_valid('abba')
        assert is_valid('noon')
        assert is_valid('radar')  # odd length actually
        assert is_valid('abccba')
        assert is_valid('aabbaa')

    def test_odd_length_palindromes(self):
        """Test odd-length valid palindromes."""
        assert is_valid('aba')
        assert is_valid('racecar')
        assert is_valid('madam')
        assert is_valid('kayak')
        assert is_valid('level')

    def test_invalid_palindromes(self):
        """Test strings that are not palindromes."""
        assert not is_valid('abcd')
        assert not is_valid('abcde')
        assert not is_valid('racecarx')
        assert not is_valid('hello')
        assert not is_valid('python')

    def test_case_sensitive(self):
        """Test that comparison is case-sensitive."""
        # These are not palindromes in case-sensitive mode
        assert not is_valid('Aa')
        assert not is_valid('ABA')

    def test_with_spaces(self):
        """Test palindromes containing spaces (spaces are considered)."""
        # Spaces break palindrome unless intentional
        assert not is_valid('a b a')
        assert is_valid('a a')

    def test_with_numbers(self):
        """Test palindromes with numeric characters."""
        assert is_valid('121')
        assert is_valid('12321')
        assert not is_valid('123')

    def test_special_characters(self):
        """Test palindromes with special characters."""
        assert is_valid('!@!')
        assert is_valid('a.a')
        assert not is_valid('a.b')


class TestIsValidTwo:
    """Test cases for is_valid_two: can be palindrome after removing at most one character."""

    def test_already_palindrome(self):
        """Strings that are already palindromes should return True."""
        assert is_valid_two('')
        assert is_valid_two('a')
        assert is_valid_two('aa')
        assert is_valid_two('aba')
        assert is_valid_two('abba')
        assert is_valid_two('racecar')

    def test_one_char_makes_palindrome(self):
        """Test strings that become palindromes after removing one character."""
        assert is_valid_two('abca')  # remove 'b' or 'c' -> 'aca'
        assert is_valid_two('abbca')  # remove 'c' -> 'abba'
        assert is_valid_two('cabbac')  # already a palindrome
        assert is_valid_two('deeee')  # remove first 'd' -> 'eeee'

    def test_cannot_fix_with_one_removal(self):
        """Strings that cannot be fixed by removing one character."""
        assert not is_valid_two('abcd')
        assert not is_valid_two('tebbem')
        assert not is_valid_two('abcccccccccccccd')

    def test_two_char_cases(self):
        """Test edge cases with two characters."""
        assert is_valid_two('aa')
        assert is_valid_two('ab')  # remove 'a' or 'b' -> single char (palindrome)

    def test_longer_strings(self):
        """Test longer strings."""
        assert is_valid_two('abcba')  # already palindrome
        assert is_valid_two('abcdba')  # remove 'c' -> 'abdba'
        assert is_valid_two('aguokepatgbnvfqmgmlcupuufxoohdfpgjdmysgvhmvffcnqxjjxqncffvmhvgsymdjgpfdhooxfuupclmgmqfvnbgtapekouga')
