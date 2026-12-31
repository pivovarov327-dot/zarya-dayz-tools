import tempfile
import unittest
from pathlib import Path
from validate_json import validate


class ValidationTests(unittest.TestCase):
    def check(self, data):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'config.json'
            path.write_text(data, encoding='utf-8')
            return validate(path)

    def test_valid(self):
        self.assertEqual(self.check('{"items": [1, 2]}'), {'items': [1, 2]})

    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError, 'duplicate key'):
            self.check('{"nested": {"x": 1, "x": 2}}')

    def test_invalid_syntax(self):
        with self.assertRaises(ValueError):
            self.check('{"items": [1,]}')

    def test_nonstandard_constant(self):
        with self.assertRaisesRegex(ValueError, 'non-standard'):
            self.check('{"x": NaN}')


if __name__ == '__main__':
    unittest.main()
