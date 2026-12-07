from abc import ABC, abstractmethod
from typing import List


class Employee(ABC):
    """Abstract base class representing a generic employee."""

    def __init__(self, name: str, hours: float) -> None:
        if hours < 0:
            raise ValueError("Working hours cannot be negative.")
        self.name = name
        self.hours = hours

    @abstractmethod
    def calculate_salary(self) -> float:
        """Calculate and return the employee's salary."""
        pass


class FullTimeEmployee(Employee):
    """Full-time employee compensated by hourly rate plus fixed bonus."""

    HOURLY_RATE: float = 25.0
    FIXED_BONUS: float = 500.0

    def calculate_salary(self) -> float:
        return self.hours * self.HOURLY_RATE + self.FIXED_BONUS


class PartTimeEmployee(Employee):
    """Part-time employee compensated strictly by hourly rate."""

    HOURLY_RATE: float = 20.0

    def calculate_salary(self) -> float:
        return self.hours * self.HOURLY_RATE


class ContractorEmployee(Employee):
    """Example extension demonstrating Open/Closed Principle without modifying existing classes."""

    HOURLY_RATE: float = 35.0

    def calculate_salary(self) -> float:
        return self.hours * self.HOURLY_RATE


class PayrollProcessor:
    """Responsible solely for processing and reporting salaries."""

    @staticmethod
    def print_salaries(employees: List[Employee]) -> None:
        for emp in employees:
            print(emp.name, emp.calculate_salary())


if __name__ == "__main__":
    employees: List[Employee] = [
        FullTimeEmployee("Ahmad", 160),
        PartTimeEmployee("Sarah", 80),
        FullTimeEmployee("Omar", 150),
    ]
    PayrollProcessor.print_salaries(employees)
