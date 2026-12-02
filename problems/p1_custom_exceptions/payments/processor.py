"""Charges accounts through a payment gateway."""
from .errors import (
    AccountNotFoundError,
    InvalidAmountError,
    InsufficientFundsError,
    GatewayError
)

class Account:
    def __init__(self, account_id, balance):
        self.account_id = account_id
        self.balance = balance


class PaymentProcessor:
    def __init__(self, gateway):
        self._gateway = gateway
        self._accounts = {}

    def register(self, account):
        self._accounts[account.account_id] = account

    def charge(self, account_id, amount):
        """Take `amount` from the account and return the new balance."""
        if account_id not in self._accounts:
            raise AccountNotFoundError(account_id)
        account = self._accounts[account_id]
        if amount <= 0:
            raise InvalidAmountError(amount)
        if amount > account.balance:
            shortfall = amount - account.balance
            raise InsufficientFundsError(account_id, account.balance, amount, shortfall)
        try:
            self._gateway.submit(account_id, amount)
        except ConnectionError as err:
            raise GatewayError(account_id) from err
        account.balance -= amount
        return account.balance
