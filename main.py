from hasDuplicate import Solution as Sol_hasDup
from isAnagram_sorting import Solution as Sol_isAna_sorting
from isAnagram_hashMap import Solution as Sol_isAna_hashMap

def hasDuplicate():
    nums = list(map(int, input("enter the list:\n").split()))
    solver = Sol_hasDup()
    hasDuplicate = solver.hasDuplicate(nums)
    print(hasDuplicate)

def anagram_sort():
    print("enter 's' and enter 't':\n")
    s = input()
    t = input()
    isAnagram = Sol_isAna_sorting().isAnagram(s, t)

    print(isAnagram)

def anagram_hashmap():
    print("enter 's' and enter 't':\n")
    s = input()
    t = input()
    isAnagram = Sol_isAna_hashMap().isAnagram(s, t)

    print(isAnagram)

if __name__ == "__main__":
    hasDuplicate()