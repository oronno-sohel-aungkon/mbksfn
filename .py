# symmetric_difference.py
# One-file Python script to compute symmetric difference of two sets

def read_set_from_input(prompt):
    s = input(prompt).strip()
    if not s:
        return set()
    return set(x.strip() for x in s.split(",") if x.strip())

def main():
    print("Set Symmetric Difference (One-file)")
    A = read_set_from_input("Enter elements of set A (comma-separated): ")
    B = read_set_from_input("Enter elements of set B (comma-separated): ")

    diff = A.symmetric_difference(B)
    common = A.intersection(B)

    print("\nSet A :", sorted(A))
    print("Set B :", sorted(B))
    print("Symmetric Difference (A △ B):", sorted(diff))
    print("Common elements (A ∩ B):", sorted(common))

if __name__ == "__main__":
    main()
