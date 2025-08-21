# test_2.py

from example2 import reverse_string

def test_basic_strings():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("abc") == "cba"

def test_empty_string():
    assert reverse_string("") == ""

def test_palindrome():
    assert reverse_string("madam") == "madam"

def test_with_spaces():
    assert reverse_string("python test") == "tset nohtyp"

