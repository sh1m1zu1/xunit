import unittest

from xunit.easy import CSVPrinter

class TestCSVPrinter(unittest.TestCase):
    def test_read(self):
        printer = CSVPrinter("Sample.csv")
        line = printer.read()
        print(line)
        self.assertEqual(3, len(line))

    def test_row(self):
        printer = CSVPrinter("Sample.csv")
        line = printer.read()
        row = line[0][0].split(',')
        print(row)
        self.assertEqual(4, len(row))

    def test_file(self):
        with self.assertRaises(FileNotFoundError):
            printer = CSVPrinter("not.csv")
            printer.read()