import unittest
from app import fibonacci, is_prime


class TestFibonacci(unittest.TestCase):
    def test_fibonacci_empty(self):
        self.assertEqual(fibonacci(0), [])
    
    def test_fibonacci_one(self):
        self.assertEqual(fibonacci(1), [0])
    
    def test_fibonacci_five(self):
        self.assertEqual(fibonacci(5), [0, 1, 1, 2, 3])


class TestIsPrime(unittest.TestCase):
    def test_prime_two(self):
        self.assertTrue(is_prime(2))
    
    def test_prime_seven(self):
        self.assertTrue(is_prime(7))
    
    def test_not_prime_four(self):
        self.assertFalse(is_prime(4))


if __name__ == '__main__':
    unittest.main()