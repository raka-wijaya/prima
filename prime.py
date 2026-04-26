print("=====================\nsalendra rakha wijaya\n241080200064\n=====================")
numbers = [13,80,8,59,82,35,40]

def cek_prime(numbers):
    if numbers < 2:
        return False
    for n in range(2, int(numbers ** 0.5) + 1):
        if numbers % n == 0:
            return False
        return True

#memeriksa angka dalam list
for numbers in numbers:
    if cek_prime(numbers):
        print(f"{numbers} adalah bilangan prime")
    else:
        print(f"{numbers} bukan bilangan prime")