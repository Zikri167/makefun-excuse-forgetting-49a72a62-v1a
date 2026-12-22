import os

ENTRY = "Sorry, my phone slid under the fridge at 6:40 and held my thumb hostage in the gap, so the dustpan had to negotiate our release."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)

if __name__ == "__main__":
    main()
