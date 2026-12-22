import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description="Показать имя процесса по PID")
parser.add_argument("--pid", type=int, required=True, help="Номер процесса")
args = parser.parse_args()

try:
    name = Path(f"/proc/{args.pid}/comm").read_text().strip()
except FileNotFoundError:
    parser.exit(1, f"Процесс с PID {args.pid} не найден\n")

print(f"PID {args.pid}: {name}")
