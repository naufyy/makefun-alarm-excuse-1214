import os

ENTRY = 'At 7:00 I screamed; at 7:09 you promoted the snooze button to manager, so now I take my orders from it.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
