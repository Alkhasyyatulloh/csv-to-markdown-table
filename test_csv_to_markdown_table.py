import unittest
from csv_to_markdown_table import to_table
class T(unittest.TestCase):
    def test_table(self):
        out=to_table([["a","b"],["1","x|y"]])
        self.assertIn("| a | b |",out); self.assertIn("x\\|y",out)
if __name__=="__main__": unittest.main()
