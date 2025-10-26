import time
import os

# Mã màu ANSI cho 7 màu cầu vồng
colors = [
    "\033[31m",  # Đỏ
    "\033[33m",  # Cam/Vàng
    "\033[32m",  # Xanh lá
    "\033[36m",  # Xanh lam
    "\033[34m",  # Xanh dương
    "\033[35m",  # Tím
    "\033[37m"   # Trắng
]

reset = "\033[0m"

# Xóa màn hình mỗi khi chạy lại
os.system("cls" if os.name == "nt" else "clear")

for i, color in enumerate(colors):
    print(color + "█" * 50 + reset)
    time.sleep(0.1)

# Hiện chữ HELLO to ở giữa
for i in range(3):
    print()
print("\033[1m\033[5m\033[37m{:^50}\033[0m".format("HELLO 🌈"))
for i in range(3):
    print()

time.sleep(1)
