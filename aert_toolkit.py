# ---------------- STACK ADT ----------------
class StackADT:
    def __init__(self):
        self.stack = []

    def push(self, x):
        self.stack.append(x)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        return "Stack is empty"

    def peek(self):
        if not self.is_empty():
            return self.stack[-1]
        return "Stack is empty"

    def is_empty(self):
        return len(self.stack) == 0

    def size(self):
        return len(self.stack)


# ---------------- FACTORIAL ----------------
def factorial(n):
    if n < 0:
        return "Invalid input"
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# ---------------- FIBONACCI ----------------
call_count_naive = 0
def fib_naive(n):
    global call_count_naive
    call_count_naive += 1

    if n <= 1:
        return n
    return fib_naive(n-1) + fib_naive(n-2)


call_count_memo = 0
def fib_memo(n, memo={}):
    global call_count_memo
    call_count_memo += 1

    if n in memo:
        return memo[n]
    if n <= 1:
        return n

    memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)
    return memo[n]


# ---------------- TOWER OF HANOI ----------------
def hanoi(n, source, helper, destination, stack):
    if n == 1:
        move = f"Move disk 1 from {source} to {destination}"
        print(move)
        stack.push(move)
        return

    hanoi(n-1, source, destination, helper, stack)

    move = f"Move disk {n} from {source} to {destination}"
    print(move)
    stack.push(move)

    hanoi(n-1, helper, source, destination, stack)


# ---------------- BINARY SEARCH ----------------
def binary_search(arr, key, low, high, stack):
    if low > high:
        return -1

    mid = (low + high) // 2
    stack.push(mid)

    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, key, low, mid - 1, stack)
    else:
        return binary_search(arr, key, mid + 1, high, stack)


# ---------------- MAIN ----------------
def main():

    # -------- FACTORIAL --------
    print("\n----- FACTORIAL -----")
    n = int(input("Enter number for factorial: "))
    print("Factorial =", factorial(n))


    # -------- FIBONACCI --------
    print("\n----- FIBONACCI -----")
    n = int(input("Enter n for Fibonacci: "))

    global call_count_naive, call_count_memo
    call_count_naive = 0
    call_count_memo = 0

    print("Naive Fibonacci:", fib_naive(n), "Calls:", call_count_naive)
    print("Memoized Fibonacci:", fib_memo(n, {}), "Calls:", call_count_memo)


    # -------- HANOI --------
    print("\n----- TOWER OF HANOI -----")
    n = int(input("Enter number of disks: "))
    stack_hanoi = StackADT()
    hanoi(n, 'A', 'B', 'C', stack_hanoi)


    # -------- BINARY SEARCH --------
    print("\n----- BINARY SEARCH -----")

    arr = list(map(int, input("Enter sorted array (space separated): ").split()))
    key = int(input("Enter element to search: "))

    stack_bs = StackADT()

    if len(arr) == 0:
        print("Array is empty")
    else:
        result = binary_search(arr, key, 0, len(arr)-1, stack_bs)
        print("Index:", result)
        print("Mid indices visited:", stack_bs.stack)


if __name__ == "__main__":
    main()
