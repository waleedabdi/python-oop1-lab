#!/usr/bin/env python3


class Coffee:
    """Represent a coffee with a supported size and tip-adjustable price."""

    VALID_SIZES = ("Small", "Medium", "Large")

    def __init__(self, size, price):
        self.size = size
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        # Reject unsupported sizes rather than changing the stored value.
        if value in self.VALID_SIZES:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        print("This coffee is great, here’s a tip!")
        self.price += 1
