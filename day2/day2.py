from helpers import File
from collections import defaultdict


WAYPOINTS = "roygbv"

def point_distance(start: str, end: str) -> int:
    """
    Given two waypoints find the distance between them
    Order of waypoints is r o y g b v and they wrap infinitely, travel is only forwards
    Therefore, r -> r = 6, r -> o = 1, o -> r = 5, etc.
    """
    def validate(c: str, param_name: str):
        if len(c) != 1 and c not in WAYPOINTS:
            raise ValueError(f"'{param_name}' must be on of the following characters '{WAYPOINTS}'")
    validate(start, "start")
    validate(end, "end")

    if start == end:
        return len(WAYPOINTS)
    start_idx = WAYPOINTS.index(start)
    end_idx = WAYPOINTS.index(end)
    return (end_idx - start_idx) % len(WAYPOINTS)



def compute_distance(instructions: str) -> int:
    """
    Given an instruction set of waypoints, compute the total distance travelled starting at "r"
    """
    start = "r"
    dist = 0
    # O(n)
    for point in instructions:
        dist += point_distance(start, point)
        start = point
    return dist

def rearrange_for_max_distance(instructions: str) -> int:
    """
    Given an instruction set of waypoints, rearrange them to get the maximum distance starting at "r", return the max distance
    """
    pass
    # Put all the letters beside eachother cuz that gives 6 always
    # But what order to put letters in after "r"?
    # vrvbvg -> rvvvbg gives the max distance
    # r o y g b v
    # so after r -> v, why? v is furthest from r
    # after v -> b, why? reverse order
    # after b -> g -> reverse order
    # go in reverse order after that!

    # Count frequency of letters
    # Time: O(n), Space: O(n)
    freq = defaultdict(int)
    for point in instructions:
        freq[point] += 1

    # start with r
    result = "r" * freq["r"] # if 0 will add an empty string so its all good
    # iterate backwards on the waypoints aside from "r", O(5) -> O(1)
    for i in range(len(WAYPOINTS)-1, 0, -1):
        point = WAYPOINTS[i]
        result += point * freq[point] # if 0 will add an empty string so its all good
    return compute_distance(result) # O(n)

def main():
    file = File("input.txt")
    input = file.first_line()
    print("input:")
    print(input)
    print(f"distance is {compute_distance(input)}")
    print(f"rearrange for max distance gives a max distance of {rearrange_for_max_distance(input)}")


if __name__ == "__main__":
    main()
