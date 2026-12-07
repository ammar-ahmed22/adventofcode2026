import pytest
from day4.day4 import length_of_smallest_instructions


@pytest.mark.parametrize(
    "barcode, expected",
    [
        ("rgbrgbrgbr", 3), # rgb
        # check r -> next is g no
        # check rg -> next is br no
        # check rgb -> next is rgb -> next is rgb -> next 1 letter is r -> rest can be anything (including gb) aka ? ok = 3 (window len)
        ("?rv", 2), # vr
        # check ? -> next is r, window = "r" ok -> next is v no (window(r) != "v") (not same as r)
        # check ?r -> next is 1 letter is v (matches ?) ok = 2 (window len)
        ("o??v???y", 5), # ovyvo
        # check o -> next is ? (window = "o") ok -> next is ? ok -> next is v (window(o) != "v")
        # check o? -> next is ?v (window = "ov") ok -> next is ?? (window = "ov") ok -> ?y no (window(ov) != ?y)
        # check o?? -> next is v?? no (window(o??) != v??)
        # check o??v -> next is ???y no (window(o??v) != ???y)
        # check o??v? -> next is 3 letters ??y (since window is 5, we can imagine there is ?? at the end of the target, ??v??, window(o??v?) == ??y?? (o = ?, ? = ?, ? = y, v = ?, ? = ?letter) )
        # return window = 5
        ("??bg?v??", 4), # bvbg (among others, i.e. ovbg, rvbg, etc.)
        # check ? -> next is ? ok -> next is b (window = "b") ok -> next is g no (window(b) != g)
        # check ?? -> next is bg (window = "bg") ok -> next is ?v no (window(bg) != ?v)
        # check ??b -> next is g?v no (window(??b) != g?v v!=b)
        # check ??bg -> next is ?v?? ok (window(??bg) == ?v??), return 4
        ("??b?????", 1), # b
        # check ? -> next is ? ok -> next is b (window = b) -> next is ? ok all the way to the end, return 1
        ("???", 1), # any
        # check ? -> next is ? ok all the way to the end, return 1
    ]
)
def test_length_of_smallest_instructions(barcode: str, expected: int):
    assert length_of_smallest_instructions(barcode) == expected
