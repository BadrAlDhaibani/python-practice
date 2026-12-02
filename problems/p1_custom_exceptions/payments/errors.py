"""Payment errors.

Every class below is a placeholder so the tests can import it. PROBLEM.md says
what each one has to become.
"""


class PaymentError(Exception):
    pass


class AccountNotFoundError(PaymentError):
    def __init__(self, account_id):
        self.account_id = account_id
        super().__init__(f"Account '{account_id}' not found")


class InvalidAmountError(PaymentError, ValueError):
    def __init__(self, amount):
        self.amount = amount
        super().__init__(f"Amount must be positive, got {amount}")


class InsufficientFundsError(PaymentError, ValueError):
    def __init__(self, account_id, balance, requested, shortfall):
        self.account_id = account_id
        self.balance = balance
        self.requested = requested
        self.shortfall = shortfall
        super().__init__(f"Account '{account_id}' has {balance} but {requested} was requested")


class GatewayError(PaymentError):
    def __init__(self, account_id):
        self.account_id = account_id
