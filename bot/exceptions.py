class TradingBotError(Exception):
    """Base exception for the application."""
    pass


class ValidationError(TradingBotError):
    """Raised when user input is invalid."""
    pass


class BinanceClientError(TradingBotError):
    """Raised when Binance API operations fail."""
    pass