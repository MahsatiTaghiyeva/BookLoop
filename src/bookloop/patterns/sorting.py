from abc import ABC, abstractmethod

from src.bookloop.models import Listing


class SortingStrategy(ABC):

    @abstractmethod
    def apply(self, query):
        pass


class NewestSortingStrategy(SortingStrategy):

    def apply(self, query):
        return query.order_by(
            Listing.created_at.desc(),
            Listing.id.desc(),
        )


class OldestSortingStrategy(SortingStrategy):

    def apply(self, query):
        return query.order_by(
            Listing.created_at.asc(),
            Listing.id.asc(),
        )


class PriceLowSortingStrategy(SortingStrategy):

    def apply(self, query):
        return query.order_by(
            Listing.price.asc().nulls_last(),
            Listing.id.asc(),
        )


class PriceHighSortingStrategy(SortingStrategy):

    def apply(self, query):
        return query.order_by(
            Listing.price.desc().nulls_last(),
            Listing.id.desc(),
        )


class ListingSorter:

    strategies = {
        "newest": NewestSortingStrategy(),
        "oldest": OldestSortingStrategy(),
        "price_low": PriceLowSortingStrategy(),
        "price_high": PriceHighSortingStrategy(),
    }

    def __init__(self, sort="newest"):
        self.sort = (
            sort if sort in self.strategies else "newest"
        )
        self.strategy = self.strategies[self.sort]

    def apply(self, query):
        return self.strategy.apply(query)