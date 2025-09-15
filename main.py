from hasDuplicate import Solution as Sol_hasDup
from isAnagram_sorting import Solution as Sol_isAna_sorting
from isAnagram_hashMap import Solution as Sol_isAna_hashMap
from twoSum import Solution as Sol_twoSum
from groupAnagram import Solution as Sol_groupAnagram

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

def twosum():
    nums = list(map(int, input("enter the list:\n").split()))
    target = int(input("enter the target:"))
    solver = Sol_twoSum()
    twoSum = solver.twoSum(nums, target)
    print(twoSum)

def groupAnagram():
    nums = list(map(str, input("enter the list:\n").split()))
    solver = Sol_groupAnagram()
    groupAna = solver.groupAnagrams(nums)
    print(groupAna)

if __name__ == "__main__":
    groupAnagram()