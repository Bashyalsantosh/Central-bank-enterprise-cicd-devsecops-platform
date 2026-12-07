
import uuid
from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class TransactionCreate(BaseModel):
    source_account: str = Field(
        min_length=8,
        max_length=34
    )

    destination_account: str = Field(
        min_length=8,
        max_length=34
    )

    amount: Decimal = Field(
        gt=0,
        max_digits=18,
        decimal_places=2
    )

    currency: Literal["NPR", "USD", "INR"] = "NPR"

    @model_validator(mode="after")
    def validate_accounts(self):
        if self.source_account == self.destination_account:
            raise ValueError(
                "Source and destination accounts must differ"
            )
        return self


class TransactionResponse(BaseModel):
    id: uuid.UUID
    source_account: str
    destination_account: str
    amount: Decimal
    currency: str
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
