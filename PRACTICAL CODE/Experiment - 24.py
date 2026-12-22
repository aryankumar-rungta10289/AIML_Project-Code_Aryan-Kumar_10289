# Experiment 24: Write a Python program to implement Alpha-Beta Pruning and demonstrate its improved efficiency over plain Min-Max search on a given game tree.


import math

visited = 0

def minimax(depth, node, is_max, values):
    global visited
    visited += 1

    if depth == 3:
        return values[node]

    if is_max:
        return max(
            minimax(depth + 1, node * 2, False, values),
            minimax(depth + 1, node * 2 + 1, False, values)
        )
    else:
        return min(
            minimax(depth + 1, node * 2, True, values),
            minimax(depth + 1, node * 2 + 1, True, values)
        )

def alpha_beta(depth, node, is_max, values, alpha, beta):
    global visited
    visited += 1

    if depth == 3:
        return values[node]

    if is_max:
        best = -math.inf
        for i in range(2):
            val = alpha_beta(depth + 1, node * 2 + i,
                             False, values, alpha, beta)
            best = max(best, val)
            alpha = max(alpha, best)

            if beta <= alpha:
                break
        return best

    else:
        best = math.inf
        for i in range(2):
            val = alpha_beta(depth + 1, node * 2 + i,
                             True, values, alpha, beta)
            best = min(best, val)
            beta = min(beta, best)

            if beta <= alpha:
                break
        return best

values = [3, 5, 6, 9, 1, 2, 0, -1]

visited = 0
result1 = minimax(0, 0, True, values)
count1 = visited

visited = 0
result2 = alpha_beta(0, 0, True, values,
                     -math.inf, math.inf)
count2 = visited

print("Min-Max Result:", result1)
print("Min-Max Nodes Visited:", count1)

print("Alpha-Beta Result:", result2)
print("Alpha-Beta Nodes Visited:", count2)
