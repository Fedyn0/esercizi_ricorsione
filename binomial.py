def binomial_coefficient(n, m):

    if m == 0 or m == n:
        return 1
    else:
        return (binomial_coefficient(n-1, m-1) + binomial_coefficient(n-1, m))


if __name__ == "__main__":
    n = 5
    m = 3
    print(binomial_coefficient(n, m))