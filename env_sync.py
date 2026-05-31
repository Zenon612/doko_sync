"""
env_sync.py - Легковесная CLI-утилита для синхронизации файлов .env и .env.example.

Этот скрипт читает ключи из .env и гарантирует, что все ключи существуют в .env.example.
Недостающие ключи добавляются с placeholder-значениями (YOUR_VALUE_HERE или пустая строка).
Существующие комментарии, пустые строки и значения в .env.example сохраняются.
"""

import argparse
import os
import re
import sys


def parse_env_keys(filepath: str) -> set[str]:
    """
    Парсит файл .env и извлекает только имена переменных (ключи).
    Args:
        filepath: Путь к файлу .env
    Returns:
        Множество имён переменных, найденных в файле
    """
    keys = set()
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                match = re.match(r'^([A-Za-z_][A-Za-z0-9_]*)\s*=', line)
                if match:
                    keys.add(match.group(1))
    except FileNotFoundError:
        print(f"Ошибка: Исходный файл '{filepath}' не найден.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Ошибка чтения файла '{filepath}': {e}", file=sys.stderr)
        sys.exit(1)
    
    return keys


def parse_example_keys(filepath: str) -> set[str]:
    """
    Парсит файл .env.example и извлекает существующие имена переменных.
    Args:
        filepath: Путь к файлу .env.example
    Returns:
        Множество имён переменных, найденных в файле
    """
    keys = set()
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                match = re.match(r'^([A-Za-z_][A-Za-z0-9_]*)\s*=', line)
                if match:
                    keys.add(match.group(1))
    except FileNotFoundError:
        return set()
    except Exception as e:
        print(f"Ошибка чтения файла '{filepath}': {e}", file=sys.stderr)
        sys.exit(1)
    
    return keys


def sync_env_files(src: str, dst: str, dry_run: bool = False) -> int:
    """
    Синхронизирует .env.example с .env, добавляя недостающие ключи.
    Args:
        src: Путь к исходному файлу .env
        dst: Путь к целевому файлу .env.example
        dry_run: Если True, только показывает, что будет изменено, без модификации файлов
    Returns:
        Код выхода (0 при успехе, 1 при ошибках)
    """
    src_keys = parse_env_keys(src)
    dst_keys = parse_example_keys(dst)
    
    missing_keys = src_keys - dst_keys
    
    if not missing_keys:
        print("Нет недостающих ключей. Файлы уже синхронизированы.")
        return 0
    
    print(f"Найдено {len(missing_keys)} недостающих ключей в {dst}:")
    for key in sorted(missing_keys):
        print(f"  - {key}")
    
    if dry_run:
        print("\n[Dry run] Файлы не были изменены.")
        return 0
    
    try:
        if os.path.exists(dst):
            with open(dst, 'r', encoding='utf-8') as f:
                content = f.read()
        else:
            content = ""
        
        with open(dst, 'a', encoding='utf-8') as f:
            if content and not content.endswith('\n'):
                f.write('\n')
            if content:
                f.write('\n')
            
            for key in sorted(missing_keys):
                f.write(f"{key}=YOUR_VALUE_HERE\n")
        
        print(f"\nУспешно добавлено {len(missing_keys)} ключей в {dst}.")
        return 0
        
    except Exception as e:
        print(f"Ошибка записи в файл '{dst}': {e}", file=sys.stderr)
        return 1


def main():
    """Точка входа для CLI-утилиты."""
    parser = argparse.ArgumentParser(
        description='Синхронизирует .env.example с .env, добавляя недостающие ключи.'
    )
    parser.add_argument(
        '--src',
        default='.env',
        help='Путь к исходному файлу .env (по умолчанию: .env)'
    )
    parser.add_argument(
        '--dst',
        default='.env.example',
        help='Путь к целевому файлу .env.example (по умолчанию: .env.example)'
    )
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Показать, что будет изменено, без модификации файлов'
    )
    
    args = parser.parse_args()
    
    exit_code = sync_env_files(args.src, args.dst, args.dry_run)
    sys.exit(exit_code)


if __name__ == '__main__':
    main()
