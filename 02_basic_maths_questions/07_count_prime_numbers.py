"""
Docstring for 02_basic_maths_questions.07_count_prime_numbers

Problem : Seive Of Eratosthenes
Leetcode : 204

"""


def count_prime(n):
    if n<2:
        return 0
    is_prime = [True] * (n+1) # Marks all numbers in the given range as Prime
    is_prime[0] = is_prime[1] = False
    p=2 # Initialize p with 2
    while p*p<=n:
        if is_prime[p]:
            for multiple in range(p*p,n+1,p):
                is_prime[multiple] = False
        p+=1
    return sum(is_prime)

if __name__ == "__main__":
    print(count_prime(7))

