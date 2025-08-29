import os

def find_duplicates_by_basename(folder):
    files = {}
    duplicates = {}

    # Recursively go through all subfolders
    for root, _, filenames in os.walk(folder):
        for filename in filenames:
            basename, extension = os.path.splitext(filename)
            path = os.path.join(root, filename)

            if basename not in files:
                files[basename] = [path]
            else:
                files[basename].append(path)

    # Filter those that have more than one copy
    for name, paths in files.items():
        if len(paths) > 1:
            duplicates[name] = paths

    return duplicates


def show_and_delete(duplicates):
    for name, paths in duplicates.items():
        print(f"\n🔁 Duplicate files with basename: {name}")
        sizes = [(path, os.path.getsize(path)) for path in paths]

        for path, size in sizes:
            print(f"  - {path} ({size/1024:.2f} KB)")

        choice = input("Do you want to delete the largest file? (y/n): ").lower()
        if choice == "y":
            largest_file = max(sizes, key=lambda x: x[1])[0]
            os.remove(largest_file)
            print(f"❌ Deleted: {largest_file}")
        else:
            print("⚠ Nothing was deleted.")

if __name__ == "__main__":
    folder = input("Enter the folder path to check: ").strip()
    duplicates = find_duplicates_by_basename(folder)

    if duplicates:
        show_and_delete(duplicates)
    else:
        print("✅ No duplicate files found by basename.")
