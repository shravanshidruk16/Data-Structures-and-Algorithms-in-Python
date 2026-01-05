def count_digits(number):
    num = number
    count = 0
    while num>0:
        num //= 10
        count += 1
    print(count)


"""
Here Time Complexity Will Be O(log10(number)) --> we are continuously divinding num by 10 so Log based to 10 is used
Since used constant space which is not depending on the input size so : Space Complexity is O(1)
"""

if __name__ == "__main__":
    count_digits(1605)

