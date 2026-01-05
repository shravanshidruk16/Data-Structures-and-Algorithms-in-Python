def check_palindrome(number):
    num = number
    reversed = 0
    while num>0:
        rem = num % 10
        reversed = (reversed*10) + rem
        num //= 10
    return number==reversed

"""
Here Time Complexity Will Be O(log10(number)) --> we are continuously divinding num by 10 so Log based to 10 is used
Since used constant space which is not depending on the input size so : Space Complexity is O(1)
"""

if __name__ == "__main__":
    print(check_palindrome(1221))