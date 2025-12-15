from enum import Enum


class CategoryExceptionCode(Enum):
    CATEGORY_NOT_FOUND = "category-not-found"
    CATEGORY_ALREADY_EXISTS = "category-already-exists"


CategoryType = [
    {
        "name": "Debt Payments",
        "description": "Loans (excluding credit card payments)",
    },
    {
        "name": "Dining & Entertainment",
        "description": "Restaurants, cafes, movies, streaming",
    },
    {
        "name": "Groceries",
        "description": "Supermarket, food",
    },
    {
        "name": "Health & Fitness",
        "description": "Doctor visits, prescriptions, gym, supplements",
    },
    {
        "name": "Housing",
        "description": "Rent, mortgage, property taxes",
    },
    {
        "name": "Income",
        "description": "Salary, freelance pay, side hustles",
    },
    {
        "name": "Insurance",
        "description": "Health, auto",
    },
    {
        "name": "Personal Care",
        "description": "Haircuts, skincare, cosmetics",
    },
    {
        "name": "Professional / Work Expenses",
        "description": "Office supplies, software",
    },
    {
        "name": "Shopping",
        "description": "Clothes, shoes, accessories",
    },
    {
        "name": "Transportation",
        "description": "Gas, public transit, Uber/Lyft, parking, dmv fees, car taxes",
    },
    {
        "name": "Travel",
        "description": "Flights, hotels, tours, car rentals",
    },
    {
        "name": "Utilities",
        "description": "Electricity, water, gas, internet, phone",
    },
    {
        "name": "Refund",
        "description": "Refunds or returns from purchases",
    },
    {
        "name": "Transfer",
        "description": "Transfers between accounts (e.g. paying off a credit card)",
    },
    {
        "name": "Other",
        "description": "Anything else",
    },
]
