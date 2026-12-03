"""Notification channels.

Every class below is a placeholder so the tests can import it. PROBLEM.md says
what each one has to become.
"""

from abc import ABC, abstractmethod


class Notifier(ABC):

    channel = None

    def __init__(self, sender_name, outbox):
        self.sender_name = sender_name
        self.outbox = outbox
        self.sent_count = 0
    
    @abstractmethod
    def format(self, message):
        ...
    
    def send(self, recipient, message):
        if not recipient or not message:
            raise ValueError("recipient and message are required")
        body = self.format(message)
        self.outbox.append((self.channel, recipient, body))
        self.sent_count += 1
        return body

class EmailNotifier(Notifier):
    
    channel = 'email'
    
    def format(self, message):
        return f"[{self.sender_name}] {message}"



class SmsNotifier(Notifier):
    
    channel = 'sms'

    def format(self, message):
        return f"{self.sender_name}: {message}"[:160]


class UrgentEmailNotifier(EmailNotifier):
    def __init__(self, sender_name, outbox, prefix='URGENT'):
        super().__init__(sender_name, outbox)
        self.prefix = prefix

    def format(self, message):
        return f"{self.prefix} {super().format(message)}"

