from pydantic import BaseModel, model_validator, Field

class StockInfo(BaseModel):
    id: int = Field(..., description="Stock ID")
    name: str = Field(..., description="Stock name")

class StockCompareRequest(BaseModel):
    stockOne: StockInfo = Field(..., description="First stock information")
    stockTwo: StockInfo = Field(..., description="Second stock information")

    @model_validator(mode='after')
    def stocks_must_be_different(self):
        stock_one_id = self.stockOne.id
        stock_two_id = self.stockTwo.id
        if stock_one_id == stock_two_id:
            raise ValueError("stockOne and stockTwo must have different stockIds")
        return self
