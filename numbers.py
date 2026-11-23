"""Utility functions for basic calculations on a list of numbers."""

from collections import Counter
from statistics import median


def sum_numbers(numbers):
    """Return the sum of all numbers in the list."""
    return sum(numbers)


def average_mean(numbers):
    """Return the arithmetic mean of the numbers in the list."""
    if not numbers:
        raise ValueError("Cannot calculate the mean of an empty list.")
    return sum(numbers) / len(numbers)


def median_and_mode(numbers):
    """Return (median, modes). Modes is a list to support tied modes."""
    if not numbers:
        raise ValueError("Cannot calculate the median or mode of an empty list.")

    middle_value = median(numbers)
    counts = Counter(numbers)
    highest_frequency = max(counts.values())
    modes = [number for number, frequency in counts.items()
             if frequency == highest_frequency]

    return middle_value, modes
