# ╭────────────────────────────────────────────╮
# │ Author: Roman Kashirov                     │
# ╰────────────────────────────────────────────╯
#                   https://github.com/kasromaha

from pydantic import BaseModel, Field, ConfigDict


class ProductCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=1, max_length=50)
    category: str
    quantity: int = Field(ge=0)


