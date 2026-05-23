from pydantic import BaseModel, Field


class CalculationRequest(BaseModel):
    a: float = Field(..., description="First number")
    b: float = Field(..., description="Second number")
    operation: str = Field(..., pattern=r'^(add|subtract|multiply|divide)$')


class CalculationResponse(BaseModel):
    result: float
    operation: str


def calculate(request: CalculationRequest) -> CalculationResponse:
    if request.operation == "add":
        result = request.a + request.b
    elif request.operation == "subtract":
        result = request.a - request.b
    elif request.operation == "multiply":
        result = request.a * request.b
    elif request.operation == "divide":
        if request.b == 0:
            raise ValueError("Cannot divide by zero")
        result = request.a / request.b
    else:
        raise ValueError(f"Unknown operation: {request.operation}")

    return CalculationResponse(result=result, operation=request.operation)


def calculate_discount(price: float, percentage: float) -> float:
    if price < 0:
        raise ValueError("Price cannot be negative")
    if percentage < 0 or percentage > 100:
        raise ValueError("Percentage must be between 0 and 100")
    return round(price - (price * percentage / 100), 2)


def validate_email(email: str) -> bool:
    if not email or "@" not in email:
        return False
    parts = email.split("@")
    if len(parts) != 2:
        return False
    if not parts[0] or not parts[1]:
        return False
    if "." not in parts[1]:
        return False
    return True


def calculate_tax(price: float, tax_rate: float) -> dict:
    if price < 0:
        raise ValueError("Price cannot be negative")
    if tax_rate < 0 or tax_rate > 50:
        raise ValueError("Tax rate must be between 0 and 50")
    tax_amount = round(price * tax_rate / 100, 2)
    total = round(price + tax_amount, 2)
    return {"price": price, "tax_rate": tax_rate, "tax_amount": tax_amount, "total": total}


def format_currency(amount: float, currency: str = "USD") -> str:
    symbols = {"USD": "$", "EUR": "€", "GBP": "£"}
    symbol = symbols.get(currency, currency)
    return f"{symbol}{amount:,.2f}"
