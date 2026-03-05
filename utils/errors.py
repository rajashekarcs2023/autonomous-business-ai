"""
Custom exceptions for the autonomous business AI.
"""


class PaymentError(Exception):
    """Raised when a payment transaction fails."""
    pass


class AgentNotFoundError(Exception):
    """Raised when a requested agent cannot be found."""
    pass


class InsufficientCreditsError(Exception):
    """Raised when the buyer has insufficient credits."""
    pass
