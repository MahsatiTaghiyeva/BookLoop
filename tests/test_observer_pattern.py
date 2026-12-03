from types import SimpleNamespace
from unittest.mock import Mock, patch

import pytest

from src.bookloop.patterns.observer import (
    ExchangeEventPublisher,
    NotificationObserver,
)


def test_publisher_notifies_observer():
    publisher = ExchangeEventPublisher()
    observer = Mock()
    exchange = Mock()

    publisher.subscribe(observer)
    publisher.notify(exchange, "created", 1)

    observer.update.assert_called_once_with(
        exchange, "created", 1
    )


def test_duplicate_subscription_is_prevented():
    publisher = ExchangeEventPublisher()
    observer = Mock()

    publisher.subscribe(observer)
    publisher.subscribe(observer)
    publisher.notify(Mock(), "created", 1)

    assert observer.update.call_count == 1


def test_unsubscribe_removes_observer():
    publisher = ExchangeEventPublisher()
    observer = Mock()

    publisher.subscribe(observer)
    publisher.unsubscribe(observer)
    publisher.notify(Mock(), "created", 1)

    observer.update.assert_not_called()


@pytest.mark.parametrize(
    "event, actor_id, expected_recipients",
    [
        ("created", 1, {2}),
        ("accepted", 2, {1}),
        ("rejected", 2, {1}),
        ("cancelled", 1, {2}),
        ("cancelled", 2, {1}),
        ("completed", 2, {1}),
        ("auto_rejected", 2, {1, 2}),
    ],
)
def test_notification_recipients(
    event,
    actor_id,
    expected_recipients,
):
    exchange = SimpleNamespace(
        proposer_id=1,
        receiver_id=2,
    )

    observer = NotificationObserver()

    with patch(
        "src.bookloop.patterns.observer.db.session"
    ) as session:

        observer.update(exchange, event, actor_id)

        notifications = [
            call.args[0]
            for call in session.add.call_args_list
        ]

        assert {
            notification.user_id
            for notification in notifications
        } == expected_recipients

        assert len(notifications) == len(
            expected_recipients
        )

        assert all(
            notification.is_read is False
            for notification in notifications
        )

        assert all(
            notification.message
            for notification in notifications
        )

        session.commit.assert_not_called()


def test_unknown_event_is_rejected():
    observer = NotificationObserver()

    with pytest.raises(ValueError):
        observer.update(Mock(), "unknown", 1)