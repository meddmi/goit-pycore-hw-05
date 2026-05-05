"""
Task 2: Extracting and Summing Numbers from Text
"""
import re
from typing import Callable, Iterator


def generator_numbers(text: str) -> Iterator[float]:
    """
    Extract floating-point numbers from text using a generator.
    
    :param text (str): Input string containing numbers.
    :return: Iterator[float]: Iterator yielding the extracted numbers.
    """

    pattern = r'\b\d+\.\d+\b'

    for match in re.finditer(pattern, text):
        yield float(match.group())

def sum_profit(text: str, generator_func: Callable[[str], Iterator[float]]) -> float:
    """
    Calculate total sum of numbers extracted from text.
    
    :param text (str): Input string containing numbers.
    :param generator_func (Callable[[str], Iterator[float]]): Generator function extracting numbers
    :return: float: Total sum of the extracted numbers.

    """
    return sum(generator_func(text))

def main() -> None:
    text = (
        "Загальний дохід працівника складається з декількох частин: "
        "1000.01 як основний дохід, доповнений додатковими надходженнями "
        "27.45 i 324.00 доларів."
    )

    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")

if __name__ == "__main__":
    main()
