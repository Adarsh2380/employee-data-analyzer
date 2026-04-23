def main():
    print("Choose Problem:")
    print("1. Max Subarray Sum")
    print("2. Smallest Subarray >= K")
    print("3. Longest Unique Substring")

    choice = int(input("Enter choice: "))

    if choice == 1:
        arr = list(map(int, input("Enter array: ").split()))
        print("Max Sum:", max_subarray(arr))

    elif choice == 2:
        arr = list(map(int, input("Enter array: ").split()))
        k = int(input("Enter K: "))
        print("Min Length:", smallest_subarray(arr, k))

    elif choice == 3:
        s = input("Enter string: ")
        print("Length:", longest_unique(s))

if __name__ == "__main__":
    main()
    