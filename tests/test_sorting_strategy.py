from unittest.mock import Mock

import pytest

from src.bookloop.patterns.sorting import (
    ListingSorter,
    SortingStrategy,
    NewestSortingStrategy,
    OldestSortingStrategy,
    PriceLowSortingStrategy,
    PriceHighSortingStrategy,
)


@pytest.mark.parametrize(
    "sort, expected_strategy",
    [
        ("newest", NewestSortingStrategy),
        ("oldest", OldestSortingStrategy),
        ("price_low", PriceLowSortingStrategy),
        ("price_high", PriceHighSortingStrategy),
    ],
)
def test_correct_sorting_strategy(sort, expected_strategy):
    sorter = ListingSorter(sort)

    assert isinstance(sorter.strategy, expected_strategy)
    assert isinstance(sorter.strategy, SortingStrategy)


@pytest.mark.parametrize(
    "sort",
    ["newest", "oldest", "price_low", "price_high"],
)
def test_strategy_applies_ordering(sort):
    query = Mock()
    sorter = ListingSorter(sort)

    result = sorter.apply(query)

    query.order_by.assert_called_once()
    assert result is query.order_by.return_value


def test_invalid_sort_uses_newest_strategy():
    sorter = ListingSorter("invalid")

    assert sorter.sort == "newest"
    assert isinstance(
        sorter.strategy,
        NewestSortingStrategy,
    )


def test_default_sorting_strategy():
    sorter = ListingSorter()

    assert sorter.sort == "newest"
    assert isinstance(
        sorter.strategy,
        NewestSortingStrategy,
    )