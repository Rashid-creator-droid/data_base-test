import pytest
import random


def test_mock_simulated_test(test_id):
    assert random.choice([True, False]), f"Simulated test failure for test ID {test_id}"
