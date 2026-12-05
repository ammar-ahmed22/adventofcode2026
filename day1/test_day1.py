from day1.day1 import find_k_common_ids

test_case = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]

def test_find_three_most_common_ids():
    expected = [76, 57, 43]
    result = find_k_common_ids(test_case, 3)
    assert sorted(expected) == sorted(result) # order doesnt matter

def test_find_three_least_common_ids():
    expected = [45, 78, 55]
    result = find_k_common_ids(test_case, 3, False)
    assert sorted(expected) == sorted(result)
