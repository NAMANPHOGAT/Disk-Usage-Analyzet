import os

def get_directory_size(path):
    total = 0
    for dirpath, _, filenames in os.walk(path):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            if os.path.exists(fp):
                total += os.path.getsize(fp)
    return total

def scan_directory(path):
    files_info = []
    dirs_info = []
    total_files = 0
    total_dirs = 0

    for root, dirs, files in os.walk(path):
        for f in files:
            fp = os.path.join(root, f)
            if os.path.exists(fp):
                size = os.path.getsize(fp)
                files_info.append((f, size))
                total_files += 1
        for d in dirs:
            dp = os.path.join(root, d)
            if os.path.exists(dp):
                size = get_directory_size(dp)
                dirs_info.append((d, size))
                total_dirs += 1

    total_size = sum(size for _, size in files_info)
    return total_files, total_dirs, total_size, files_info, dirs_info

def print_summary(path):
    total_files, total_dirs, total_size, files_info, dirs_info = scan_directory(path)

    print("====== Disk Usage Summary ======")
    print(f"Scanned files      : {total_files}")
    print(f"Scanned directories: {total_dirs}")
    print(f"Total size         : {total_size / 1024:.1f} KB ({total_size} bytes)\n")

    files_info.sort(key=lambda x: x[1], reverse=True)
    dirs_info.sort(key=lambda x: x[1], reverse=True)

    print("Top files:")
    for i, (f, s) in enumerate(files_info[:5], 1):
        print(f"{i}. {s / 1024:.1f} KB\t{f}")

    print("\nTop directories (aggregated):")
    for i, (d, s) in enumerate(dirs_info[:5], 1):
        print(f"{i}. {s / 1024:.1f} KB\t{d}")

    print("===============================")

if __name__ == "__main__":
    path = input("Enter directory to analyze: ").strip()
    if not os.path.exists(path):
        print("❌ Path not found!")
    else:
        print_summary(path)
