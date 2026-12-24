def isPrime(i):
    if i <= 1:
        return False

    divisor = 2
    while divisor < i:
        if i % divisor == 0:
            return False
        divisor += 1
    return True

def main():
    No = int(input("Enter the Number : "))

    if isPrime(No):
        print("The Number is Prime")
    else:
        print("The Number os NOT Prime")

if __name__ == "__main__":
    main()







"""
• if i <= 1: return False — Prime numbers must be greater than 1 (so 1, 0, and negative numbers
 are immediately rejected).
• divisor = 2 — We start at 2 because every number divides by 1 (so 1 tells us nothing), 
and dividing by 0 crashes the program.
• while divisor < i: — We stop right before i because every number divides by itself (i % i == 0), 
so checking i would wrongly mark prime numbers as not prime.
• if i % divisor == 0: — Checks if i divides evenly with zero remainder; 
if it does, i has an extra factor.
• return False — Exits immediately as soon as one extra factor is found, 
because we already proved it is not prime.
• divisor += 1 — Moves to the next number (2 -> 3 -> 4...) so the loop keeps checking 
and doesn't run forever.
• return True — Runs only if the loop finishes without finding any factors, 
proving 1 and i are the only divisors.
"""