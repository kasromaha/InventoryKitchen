# Pydantic Validation Demo

Небольшой учебный проект, показывающий валидацию входных данных через Pydantic v2.

## Что показывает проект

- вложенные Pydantic-модели;
- field_validator;
- TypeAdapter для списка объектов;
- обработку ошибок валидации;
- тесты на корректные и некорректные данные.

## Стек

- Python 3.12
- Pydantic v2
- Pytest

## Как запустить

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/app/main.py