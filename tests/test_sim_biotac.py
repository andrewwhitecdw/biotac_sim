import argparse
import unittest

try:
    from sim_biotac import str2bool
    IMPORT_OK = True
    IMPORT_ERROR = ''
except Exception as exc:
    str2bool = None
    IMPORT_OK = False
    IMPORT_ERROR = str(exc)


@unittest.skipUnless(IMPORT_OK, f'sim_biotac import failed: {IMPORT_ERROR}')
class TestStr2Bool(unittest.TestCase):
    def test_true_values(self):
        for value in ('yes', 'Yes', 'true', 'True', 't', 'y', '1'):
            self.assertIs(str2bool(value), True)

    def test_false_values(self):
        for value in ('no', 'No', 'false', 'False', 'f', 'n', '0'):
            self.assertIs(str2bool(value), False)

    def test_bool_passthrough(self):
        self.assertIs(str2bool(True), True)
        self.assertIs(str2bool(False), False)

    def test_invalid_value(self):
        with self.assertRaises(argparse.ArgumentTypeError):
            str2bool('maybe')

    def test_argparse_integration(self):
        parser = argparse.ArgumentParser()
        parser.add_argument('--extract_stress', default=False, type=str2bool)
        parser.add_argument('--export_results', default=True, type=str2bool)
        args = parser.parse_args([
            '--extract_stress', 'False', '--export_results', 'No',
        ])
        self.assertIs(args.extract_stress, False)
        self.assertIs(args.export_results, False)

        args = parser.parse_args([
            '--extract_stress', 'True', '--export_results', '1',
        ])
        self.assertIs(args.extract_stress, True)
        self.assertIs(args.export_results, True)


