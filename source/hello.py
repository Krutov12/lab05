import platform
import sys
from datetime import datetime


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "world"
    print(f"Hello appsec world from @{name}")
    print(f"Python {sys.version.split()[0]} on {platform.system()}")
    print(datetime.now().isoformat(timespec="seconds"))


if __name__ == "__main__":
    main()
