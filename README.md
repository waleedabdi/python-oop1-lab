# Python OOP Bookstore

A small object-oriented Python lab that models a bookstore's books and coffee drinks.

## Features

### Book

- Stores a required title and page count.
- Validates page count assignments as integers.
- Prints a reading message when `turn_page()` is called.

### Coffee

- Stores a required size and price.
- Accepts only `Small`, `Medium`, or `Large` sizes.
- Adds $1 to the price and prints a tip message when `tip()` is called.

## Usage

```python
from lib.book import Book
from lib.coffee import Coffee

book = Book("And Then There Were None", 272)
book.turn_page()

coffee = Coffee(size="Large", price=3.50)
coffee.tip()
print(coffee.price)
```

## Testing

Run the complete test suite:

```console
pytest -x
```

Run one test module:

```console
pytest -x lib/testing/book_test.py
pytest -x lib/testing/coffee_test.py
```

## Test Results

![Passing pytest results](screenshots/test-results.svg)

## Installation

```console
pipenv install
pipenv shell
pytest -x
```

## Project Structure

- `lib/book.py` - Book model
- `lib/coffee.py` - Coffee model
- `lib/testing/` - Book and coffee tests
- `screenshots/` - Completed test screenshot

## Resources

- [Python Classes](https://docs.python.org/3/tutorial/classes.html)

