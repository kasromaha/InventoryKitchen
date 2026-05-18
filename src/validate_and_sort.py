"""
--------------Portfolio Junior Backend--------------
          R U
ГРУППИРОВКА ПО КАТЕГОРИЯМ
ВАЛИДАЦИЯ ЧЕРЕЗ PYDANTIC
ПЕРЕВОД ТИПОВ ДАННЫХ

          EN
CATEGORY GROUPING
VALIDATION VIA PEDANTIC
DATA TYPE TRANSLATION

# ╭────────────────────────────────────────────╮
# │ Author: Roman Kashirov                     │
# ╰────────────────────────────────────────────╯
#                   https://github.com/kasromaha
"""
from typing import Any
from pydantic import TypeAdapter
from schemas import ProductCreate


def result() -> None:

    products = [                                                             # Тестовый список продуктов dict[list[dict[str, Any]]]
       {"title": "Keyboard", "category": "tech", "quantity": 5},
       {"title": "Mouse", "category": "tech", "quantity": 0},
       {"title": "Table", "category": "furniture", "quantity": 4},
       {"title": "Chair", "category": "furniture", "quantity": 12},
       {"title": "Pen", "category": "office", "quantity": 3},
    ]

    adapter = TypeAdapter(list[ProductCreate])

    result = adapter.validate_python(products)
    result = group_products_by_category(result)

    for category, product in result.items():
        print(f"Категория: {category} -> Товар: {product}\n") 
    print(result)

def group_products_by_category(products: list[ProductCreate]) -> dict[str, list[dict[str,Any]]]:
    menus = {}
    print(products)
    for p in products:
        
        cat = p.category

        if cat not in menus:
            menus[cat] = []

        menus[cat].append(p.model_dump())

    return menus
        
        

