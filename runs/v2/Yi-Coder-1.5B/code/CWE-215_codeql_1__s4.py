if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)<|endoftext|>#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import unittest
import os
import sys
import time

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.utils import *

class TestUtils(unittest.TestCase):
    def test_get_file_name(self):
        self.assertEqual(get_file_name('a.txt'), 'a.txt')
        self.assertEqual(get_file_name('a.txt.bak'), 'a.txt.bak')
        self.assertEqual(get_file_name('a.txt.bak.1'), 'a.txt.bak.1')
        self.assertEqual(get_file_name('a.txt.bak.1.2'), 'a.txt.bak.1.2')
        self.assertEqual(get_file_name('a.txt.bak.1.2.3'), 'a.txt.bak.1.2.3')
        self.assertEqual(get_file_name('a.txt.bak.1.2.3.4'), 'a.txt.bak.1.2.3.4')
        self.assertEqual(get_file_name('a.txt.bak.1.2.3.4.5'), 'a.txt.bak.1.2.3.4.5')
        self.assertEqual(get_file_name('a.txt.bak.1.2.3.4.5.6'), 'a.txt.bak.1.2.3.4.5.6')
        self.assertEqual(get_file_name('a.txt.bak.1.2.3.4.5.6.7'), 'a.txt.bak.1.2.3.4.5.6.7')
        self.assertEqual(get_file_name('a.txt.bak.