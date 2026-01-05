def armstrong_number(number):
    num = number
    length = len(str(number))
    armstrong_no = 0
    while num>0:
        rem = num%10
        armstrong_no = armstrong_no + rem**length
        num //= 10
    return number == armstrong_no

"""
Here Time Complexity Will Be O(log10(number)) --> we are continuously divinding num by 10 so Log based to 10 is used
Since used constant space which is not depending on the input size so : Space Complexity is O(1)
"""

if __name__ == "__main__":
    print(armstrong_number(153))
