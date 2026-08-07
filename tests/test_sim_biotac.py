import argparse
import unittest

from sim_biotac import str2bool


class TestBoolArguments(unittest.TestCase):
    def _parse(self, value, default=False):
        parser = argparse.ArgumentParser()
        parser.add_argument('--flag', type=str2bool, default=default)
        return parser.parse_args(['--flag', value]).flag

    def test_false_string_parsed_as_false(self):
        self.assertFalse(self._parse('False'))

    def test_zero_string_parsed_as_false(self):
        self.assertFalse(self._parse('0'))

    def test_true_string_parsed_as_true(self):
        self.assertTrue(self._parse('True'))

    def test_invalid_value_raises(self):
        parser = argparse.ArgumentParser()
        parser.add_argument('--flag', type=str2bool, default=False)
        with self.assertRaises(SystemExit):
            parser.parse_args(['--flag', 'maybe'])


