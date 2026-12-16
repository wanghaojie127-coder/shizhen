#!/usr/bin/env python3
"""启动拾帧本地工作台。首次运行仅创建本地配置、目录与数据库。"""
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
CORE = ROOT / "框架"


def main():
    if sys.version_info < (3, 9):
        sys.exit("请使用 Python 3.9 或更新版本。")
    os.chdir(ROOT)
    config = ROOT / "配置.json"
    if not config.exists():
        template = (ROOT / "配置.example.json").read_text(encoding="utf-8")
        with config.open("x", encoding="utf-8") as f:
            f.write(template)
    cfg = json.loads(config.read_text(encoding="utf-8"))
    for key in ("待加工目录", "成片目录", "工作区目录", "参考目录", "学习目录", "运行状态目录", "可清理缓存目录"):
        if cfg.get(key):
            (ROOT / Path(cfg[key]).expanduser()).mkdir(parents=True, exist_ok=True)
    db = ROOT / cfg["数据库位置"]
    if not db.exists():
        subprocess.run([sys.executable, str(CORE / "sop.py"), "init"], check=True)
    os.execv(sys.executable, [sys.executable, str(CORE / "server.py"), *sys.argv[1:]])


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        sys.exit(f"启动失败，请检查 Python、目录权限和配置.json。{exc}")
