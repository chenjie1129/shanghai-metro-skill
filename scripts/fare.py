#!/usr/bin/env python3
"""上海轨道交通单程票价计算（2026-12-01 起新计价规则）。

规则（上海申通地铁集团官方公告，2026-11-23）：
    起乘价 3 元，起乘间距 0-4 公里；
    后续每 4、4、4、7、7、10、10 公里加 1 元；
    50 公里以上每 15 公里加 1 元。

用法：
    python3 fare.py 18.5        # 按里程(公里)算单程票价
    python3 fare.py --table     # 打印票价对照表
    python3 fare.py 4 8 12 30   # 批量计算多个里程
"""

import math
import sys

# 分段上界（含）-> 票价；上界为「含」语义（≤4 公里 = 3 元）
BANDS = [
    (4, 3),
    (8, 4),
    (12, 5),
    (16, 6),
    (23, 7),
    (30, 8),
    (40, 9),
    (50, 10),
]


def fare_from_km(km: float) -> int:
    """按乘车里程返回单程票价（元）。"""
    if km <= 0:
        return 3
    for upper, price in BANDS:
        if km <= upper:
            return price
    # 超过 50 公里的部分每满或不足 15 公里加 1 元；区间上界包含在本档。
    return 10 + math.ceil((km - 50) / 15)


def print_table() -> None:
    """打印票价对照表。"""
    rows = [
        (0, 4, 3),
        (4, 8, 4),
        (8, 12, 5),
        (12, 16, 6),
        (16, 23, 7),
        (23, 30, 8),
        (30, 40, 9),
        (40, 50, 10),
        (50, 65, 11),
        (65, 80, 12),
        (80, 95, 13),
        (95, 110, 14),
        (110, 125, 15),
    ]
    print("里程区间(km)  票价(元)")
    for lo, hi, price in rows:
        print(f"  {lo:>3}–{hi:<3}     {price}")
    print("  125 以上     每 15 km 加 1 元")


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__, file=sys.stderr)
        return 1
    if argv[0] == "--table":
        print_table()
        return 0
    for arg in argv:
        try:
            km = float(arg)
        except ValueError:
            print(f"Error: 无法解析里程 '{arg}'，请输入数字（公里）。", file=sys.stderr)
            return 1
        if km < 0:
            print(f"Error: 里程不能为负：{arg}", file=sys.stderr)
            return 1
        print(f"{km} km -> {fare_from_km(km)} 元")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
