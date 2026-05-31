# env_sync.py

Легковесная CLI-утилита для автоматической синхронизации файлов `.env` и `.env.example`.


`env_sync.py` автоматически гарантирует, что все ключи из `.env` существуют в `.env.example`, добавляя недостающие ключи с placeholder-значениями.

## Возможности

- **Zero-dependency**: Использует только стандартную библиотеку Python (os, sys, argparse, re)
- **Безопасность по умолчанию**: Новые ключи получают placeholder-значения (`YOUR_VALUE_HERE`), а не реальные значения из `.env`
- **Не деструктивно**: Сохраняет существующие комментарии, пустые строки и значения в `.env.example`
- **Режим dry-run**: Предварительный просмотр изменений перед применением
- **Готов для pre-commit**: Возвращает корректные коды выхода для интеграции с хуками
- **Python 3.10+**: Современные type hints и синтаксис

## Установка

Скопируйте `env_sync.py` в корень вашего проекта.

## Использование

### Базовое использование

```bash
# Синхронизация .env.example с .env (пути по умолчанию)
python env_sync.py

# Указание кастомных путей
python env_sync.py --src .env.local --dst .env.example

# Dry-run - показать изменения без модификации файлов
python env_sync.py --dry-run
```

### Опции CLI

- `--src`: Путь к исходному файлу `.env` (по умолчанию: `.env`)
- `--dst`: Путь к целевому файлу `.env.example` (по умолчанию: `.env.example`)
- `--dry-run`: Показать изменения без модификации файлов

### Коды выхода

- `0`: Успех (файлы синхронизированы или изменений не требуется)
- `1`: Ошибка (ошибки чтения/записи файлов)

## Интеграция с pre-commit

Добавьте в ваш `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: local
    hooks:
      - id: env-sync
        name: Sync .env.example with .env
        entry: python env_sync.py
        language: system
        pass_filenames: false
        always_run: true
```

### Альтернатива: запускать только при изменении .env

```yaml
repos:
  - repo: local
    hooks:
      - id: env-sync
        name: Sync .env.example with .env
        entry: python env_sync.py
        language: system
        pass_filenames: false
        files: '^\.env$'
```

## Как это работает

1. Парсит имена переменных (ключи) из `.env`
2. Парсит существующие ключи из `.env.example`
3. Определяет недостающие ключи (ключи в `.env`, но не в `.env.example`)
4. Добавляет недостающие ключи в `.env.example` с placeholder-значениями
5. Сохраняет всё существующее содержимое (комментарии, пустые строки, значения)

## Пример

**До:**

`.env`:
```env
DB_HOST=localhost
DB_PORT=5432
API_KEY=secret123
NEW_FEATURE=true
```

`.env.example`:
```env
DB_HOST=localhost
DB_PORT=5432
API_KEY=YOUR_VALUE_HERE
```

**После запуска `python env_sync.py`:**

`.env.example`:
```env
DB_HOST=localhost
DB_PORT=5432
API_KEY=YOUR_VALUE_HERE

NEW_FEATURE=YOUR_VALUE_HERE
```

## Безопасность

- Значения из `.env` **никогда не копируются** в `.env.example`
- Новые ключи всегда получают placeholder-значения (`YOUR_VALUE_HERE`)
- Синхронизируются только имена переменных, а не значения

## Лицензия

MIT License — свободно используйте в своих проектах.
