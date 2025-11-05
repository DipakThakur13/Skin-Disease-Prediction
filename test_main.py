import unittest
from main import app, model

class TestApp(unittest.TestCase):
    def test_model_loads(self):
        self.assertIsNotNone(model)

if __name__ == "__main__":
    unittest.main()
