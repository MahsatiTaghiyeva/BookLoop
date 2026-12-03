from abc import ABC, abstractmethod

from src.bookloop.extensions import db
from src.bookloop.models.notification import Notification


class ExchangeObserver(ABC):

    @abstractmethod
    def update(self, exchange, event, actor_id):
        pass


class NotificationObserver(ExchangeObserver):

    def update(self, exchange, event, actor_id):

        if event == "created":
            recipients = {exchange.receiver_id}
            message = "You have received a new exchange request."

        elif event == "auto_rejected":
            recipients = {
                exchange.proposer_id,
                exchange.receiver_id,
            }
            message = (
                "An exchange request was rejected because "
                "a listing is no longer available."
            )

        elif event in (
            "accepted",
            "rejected",
            "cancelled",
            "completed",
        ):
            recipients = {
                exchange.proposer_id,
                exchange.receiver_id,
            }

            recipients.discard(actor_id)

            message = f"Your exchange request has been {event}."

        else:
            raise ValueError(f"Unsupported exchange event: {event}")

        for user_id in sorted(recipients):
            notification = Notification(
                user_id=user_id,
                message=message,
                is_read=False,
            )

            db.session.add(notification)


class ExchangeEventPublisher:

    def __init__(self):
        self._observers = []

    def subscribe(self, observer):
        if observer not in self._observers:
            self._observers.append(observer)

    def unsubscribe(self, observer):
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, exchange, event, actor_id=None):
        for observer in tuple(self._observers):
            observer.update(
                exchange,
                event,
                actor_id,
            )


exchange_publisher = ExchangeEventPublisher()
exchange_publisher.subscribe(NotificationObserver())