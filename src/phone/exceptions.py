class PhoneNotFoundError(Exception):
    """Raised when a phone record is not found."""


class PhoneAlreadyExistsError(Exception):
    """Raised when attempting to create a phone record that already exists."""

