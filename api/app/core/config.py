from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Tax Calcuator"
    TAX_TABLE: list[dict[str, int | float]] = [
        {
            "start": 0,
            "end": 18200,
            "rate": 0
        },
        {
            "start": 18200,
            "end": 45000,
            "rate": 0.16
        },
        {
            "start": 45000,
            "end": 135000,
            "rate": 0.3
        },
        {
            "start": 135000,
            "end": 190000,
            "rate": 0.37
        },
        {
            "start": 190000,
            "end": 999999999,
            "rate": 0.45
        }
    ]
    MEDICARE_LEVY: float = 0.02
    TAX_BUFFER: float = 0.005
    SUPER_RATE: float = 0.12
    ANNUAL_EXPENSES: float = 5000

settings = Settings()