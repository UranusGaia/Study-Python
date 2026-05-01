import unittest
import doctest
from unittest.mock import MagicMock, patch, call

# --- function under test ---
def add(a: int, b: int) -> int:
    """
    Add two numbers.

    >>> add(2, 3)
    5
    >>> add(-1, 1)
    0
    >>> add(0, 0)
    0
    """
    return a + b

def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("cannot divide by zero")
    return a / b

def fetch_data(url: str) -> dict:
    import urllib.request
    # In real code this would make an HTTP request
    raise NotImplementedError("would do real HTTP here")


# --- TestCase ---
class TestAdd(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(add(2, 3), 5)

    def test_negative(self):
        self.assertEqual(add(-1, -2), -3)

    def test_zero(self):
        self.assertEqual(add(0, 0), 0)


class TestDivide(unittest.TestCase):
    def test_normal(self):
        self.assertAlmostEqual(divide(10, 3), 3.333, places=3)

    def test_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(5, 0)

    def test_by_zero_message(self):
        with self.assertRaisesRegex(ZeroDivisionError, "cannot divide by zero"):
            divide(1, 0)


class TestWithSetup(unittest.TestCase):
    def setUp(self):
        self.data = [1, 2, 3, 4, 5]

    def tearDown(self):
        self.data.clear()

    def test_sum(self):
        self.assertEqual(sum(self.data), 15)

    def test_length(self):
        self.assertEqual(len(self.data), 5)


class TestMocking(unittest.TestCase):
    def test_mock_basic(self):
        mock = MagicMock()
        mock.method.return_value = 42
        self.assertEqual(mock.method(), 42)
        mock.method.assert_called_once()

    @patch("builtins.open", create=True)
    def test_patch(self, mock_open):
        mock_open.return_value.__enter__.return_value.read.return_value = "hello"
        with open("fake.txt") as f:
            content = f.read()
        self.assertEqual(content, "hello")

    def test_side_effect(self):
        mock = MagicMock()
        mock.side_effect = [1, 2, ValueError("stop")]
        self.assertEqual(mock(), 1)
        self.assertEqual(mock(), 2)
        with self.assertRaises(ValueError):
            mock()


class TestParametrized(unittest.TestCase):
    """Simulate parametrized tests with subTest."""
    def test_add_cases(self):
        cases = [(1, 2, 3), (0, 0, 0), (-1, 1, 0), (100, -50, 50)]
        for a, b, expected in cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(add(a, b), expected)


if __name__ == "__main__":
    # Run doctests first
    results = doctest.testmod(verbose=False)
    print(f"doctest: {results.attempted} tests, {results.failed} failures")

    # Run unittests
    unittest.main(verbosity=2)
