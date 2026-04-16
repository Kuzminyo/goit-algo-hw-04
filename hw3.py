import sys
from pathlib import Path
from colorama import init, Fore, Style

init(autoreset=True)

PIPE        = "┃ "
TEE         = "┣ "
LAST        = "┗ "
BLANK       = "  "

DIR_COLOR   = Fore.CYAN + Style.BRIGHT   
FILE_COLOR  = Fore.WHITE                  
ROOT_COLOR  = Fore.YELLOW + Style.BRIGHT 


def visualize(path: Path, prefix: str = "") -> None:

    try:
        entries = sorted(path.iterdir(), key=lambda e: (e.is_file(), e.name.lower()))
    except PermissionError:
        print(prefix + Fore.RED + "[Доступ заборонено]")
        return

    for index, entry in enumerate(entries):
        is_last = (index == len(entries) - 1)

        connector = LAST if is_last else TEE
  
        extension = BLANK if is_last else PIPE

        if entry.is_dir():
            icon = "📂"
            print(f"{prefix}{connector}{DIR_COLOR}{icon} {entry.name}/")
            visualize(entry, prefix + extension)
        else:
            icon = "📜"
            print(f"{prefix}{connector}{FILE_COLOR}{icon} {entry.name}")


def main() -> None:

    if len(sys.argv) != 2:
        print(Fore.RED + "Помилка: потрібен рівно один аргумент — шлях до директорії.")
        print(Fore.YELLOW + f"Використання: python {sys.argv[0]} /шлях/до/директорії")
        sys.exit(1)

    target = Path(sys.argv[1])

    if not target.exists():
        print(Fore.RED + f"Помилка: шлях '{target}' не існує.")
        sys.exit(1)

    if not target.is_dir():
        print(Fore.RED + f"Помилка: '{target}' не є директорією.")
        sys.exit(1)

    print(ROOT_COLOR + f"📦 {target.resolve().name}")
    visualize(target)

if __name__ == "__main__":
    main()