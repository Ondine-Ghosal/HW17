def coin_combinations(n):
    for a in range(n // 500 + 1):
        for b in range((n - a * 500) // 100 + 1):
            for c in range((n - a * 500 - b * 100) // 10 + 1):
                for d in range((n - a * 500 - b * 100 - c * 10) // 5 + 1):
                    e = n - (a * 500 + b * 100 + c * 10 + d * 5)
                    print("500:", a, "100:", b, "10:", c, "5:", d, "1:", e)

x = int(input("Enter n: "))
coin_combinations(x)
