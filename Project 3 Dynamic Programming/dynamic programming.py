def ChangeMaking(D, n):
    # Initialize the array to store the minimum number of coins needed for each amount
    F = [float('inf')] * (n + 1)
    F[0] = 0
    
    # Compute the minimum number of coins for each amount from 1 to 'n'
    for i in range(1, n + 1):
        temp = float('inf')
        j = 0
        while j < len(D) and i >= D[j]:
            temp = min(F[i - D[j]], temp)
            j = j + 1
        F[i] = temp + 1
    
    return F[n]

# Test cases
D_1 = [1, 3, 4]
n_1 = 19
result_1 = ChangeMaking(D_1, n_1)
print(f"Denominations: {D_1}, Change amount: {n_1}, Minimum coins: {result_1}")

D_2 = [1, 5, 10, 20, 25]
n_2 = 77

result_2 = ChangeMaking(D_2, n_2)
print(f"Denominations: {D_2}, Change amount: {n_2}, Minimum coins: {result_2}")

D_3 = [1, 4, 7, 11]
n_3 = 25
result_3 = ChangeMaking(D_3, n_3)
print(f"Denominations: {D_3}, Change amount: {n_3}, Minimum coins: {result_3}")

D_4 = [1, 5, 7, 13]
n_4 = 24
result_4 = ChangeMaking(D_4, n_4)
print(f"Denominations: {D_4}, Change amount: {n_4}, Minimum coins: {result_4}")
