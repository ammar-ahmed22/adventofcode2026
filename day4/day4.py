from helpers import File

def length_of_smallest_instructions(barcode: str) -> int:
    # ("rgbrgbrgbr", 3), # rgb
    # check r -> next is g no
    # check rg -> next is br no
    # check rgb -> next is rgb -> next is rgb -> next 1 letter is r -> rest can be anything (including gb) aka ? ok = 3 (window len)
    # ("?rv", 2), # vr
    # check ? -> next is r, window = "r" ok -> next is v no (window(r) != "v") (not same as r)
    # check ?r -> next is 1 letter is v (matches ?) ok = 2 (window len)
    # ("o??v???y", 5), # ovyvo
    # check o -> next is ? (window = "o") ok -> next is ? ok -> next is v (window(o) != "v")
    # check o? -> next is ?v (window = "ov") ok -> next is ?? (window = "ov") ok -> ?y no (window(ov) != ?y)
    # check o?? -> next is v?? no (window(o??) != v??)
    # check o??v -> next is ???y no (window(o??v) != ???y)
    # check o??v? -> next is 3 letters ??y (since window is 5, we can imagine there is ?? at the end of the target, ??v??, window(o??v?) == ??y?? (o = ?, ? = ?, ? = y, v = ?, ? = ?letter) )
    # return window = 5
    # ("??bg?v??", 4), # bvbg (among others, i.e. ovbg, rvbg, etc.)
    # check ? -> next is ? ok -> next is b (window = "b") ok -> next is g no (window(b) != g)
    # check ?? -> next is bg (window = "bg") ok -> next is ?v no (window(bg) != ?v)
    # check ??b -> next is g?v no (window(??b) != g?v v!=b)
    # check ??bg -> next is ?v?? ok (window(??bg) == ?v??), return 4
    # ("??b?????", 1), # b
    # check ? -> next is ? ok -> next is b (window = b) -> next is ? ok all the way to the end, return 1
    # ("???", 1), # any
    # check ? -> next is ? ok all the way to the end, return 1
    def chars_equal(ca: str, cb: str) -> bool:
        if ca == "?" or cb == "?":
            return True
        return ca == cb

    def windows_match(a: str, b: str) -> bool:
        if len(a) != len(b):
            raise ValueError("must be the same length")

        for i in range(len(a)):
            if not chars_equal(a[i], b[i]):
                return False
        return True

    def update_window(prev: str, next: str) -> str:
        if len(prev) != len(next):
            raise ValueError("must be the same length")
        result = ""
        for i in range(len(prev)):
            if next[i] == "?" and prev[i] != "?":
                result += prev[i]
            else:
                result += next[i]
        return result

    n = len(barcode)
    # iterate over each size of window possible
    for k in range(1, n):
        window = barcode[0:k]
        # iterate over each window
        for i in range(k, n, k):
            # if next window is the last one or will go past
            if i + k >= n:
                # add ? to the end if it will go past
                next_window = barcode[i:n] + "?" * (i + k - n)
                # check if the last window matches
                if windows_match(window, next_window):
                    # return if it does
                    return len(window)
            else:
                # update next window
                next_window = barcode[i:i+k]

            # if windows don't match, move to next size
            if not windows_match(window, next_window):
                break
            # update windows by merging them (i.e. prev = "o??", next = "??v", new = "o?v", etc.)
            window = update_window(window, next_window)

    # if we get to end, the whole thing is the smallest
    return len(barcode)


def main():
    input = File("./input.txt")
    total_instructions = 0
    for barcode in input.lines():
        total_instructions += length_of_smallest_instructions(barcode)

    print(f"total instruction length is {total_instructions}")

    concatenated_barcode = "".join(input.lines())
    print(f"assuming file is one long barcode, instruction length is {length_of_smallest_instructions(concatenated_barcode)}")

if __name__ == "__main__":
    main()
