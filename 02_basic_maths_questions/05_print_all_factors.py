from math import sqrt

def print_all_factors_brute_force(number):
    num = number
    factors = []
    for i in range(1,num+1):
        if num % i == 0:
            factors.append(i)
    print(factors)

def optimized_factors(number):
    num = number
    factors = []
    for i in range(1,int(sqrt(num))+1):
        if num%i == 0:
            factors.append(i)
            if num//i != i:
                factors.append(num//i)
    
    print(sorted(factors))

if __name__ == "__main__":
    print_all_factors_brute_force(40)
    optimized_factors(40)