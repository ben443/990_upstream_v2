#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import unittest
import os
import struct
import tempfile
import shutil

from Utils import Utils


class TestUtils(unittest.TestCase):
    def setUp(self):
        self.utils = Utils()

    def test_flatten(self):
        self.assertEqual(Utils.flatten([]), [])
        self.assertEqual(Utils.flatten([[1, 2], [3, 4]]), [1, 2, 3, 4])
        self.assertEqual(Utils.flatten([[1], [2, 3], [4]]), [1, 2, 3, 4])
        self.assertEqual(Utils.flatten([[], [1, 2]]), [1, 2])
        self.assertEqual(Utils.flatten(1), [1])
        self.assertEqual(Utils.flatten("hello"), ["hello"])

    def test_pairwise(self):
        self.assertEqual(list(Utils.pairwise([1, 2, 3, 4])), [(1, 2), (3, 4)])
        self.assertEqual(list(Utils.pairwise([1, 2, 3, 4, 5])), [(1, 2), (3, 4)])
        self.assertEqual(list(Utils.pairwise([])), [])
        self.assertEqual(list(Utils.pairwise([1])), [])

    def test_paths_exists(self):
        # Create a temporary directory and file
        test_dir = tempfile.mkdtemp()
        test_file = os.path.join(test_dir, "test_file.txt")
        with open(test_file, 'w') as f:
            f.write("test")

        # Test existing paths
        try:
            Utils.paths_exists([test_dir, test_file])
        except FileNotFoundError:
            self.fail("paths_exists raised FileNotFoundError unexpectedly!")

        # Test non-existing path
        non_existing_file = os.path.join(test_dir, "non_existing.txt")
        with self.assertRaises(FileNotFoundError):
            Utils.paths_exists([test_file, non_existing_file])

        # Cleanup
        shutil.rmtree(test_dir)

    def test_to_int(self):
        self.assertEqual(Utils.to_int(123), 123)
        self.assertEqual(Utils.to_int("123", 10), 123)
        self.assertEqual(Utils.to_int("0x7b", 16), 123)
        self.assertEqual(Utils.to_int(" 123 ", 10), 123)
        self.assertEqual(Utils.to_int(" 0x7b ", 16), 123)

    def test_to_bytearray(self):
        # Test with bytearray and bytes
        b_arr = bytearray([1, 2, 3])
        self.assertEqual(self.utils.to_bytearray(b_arr), b_arr)
        b = bytes([1, 2, 3])
        self.assertEqual(self.utils.to_bytearray(b), b)

        # Struct format "Q" is unsigned long long (8 bytes)
        expected_bytes = struct.pack("2Q", 1, 2)

        # Test with nested list of ints
        nested_lst = [[1], [2]]
        self.assertEqual(self.utils.to_bytearray(nested_lst), expected_bytes)

        # Test with int
        self.assertEqual(self.utils.to_bytearray(123), struct.pack("Q", 123))

    def test_human_size(self):
        self.assertEqual(Utils.human_size(500), "0x1f4 (500 B)")
        self.assertEqual(Utils.human_size(1024), "0x400 (1 K)")
        self.assertEqual(Utils.human_size(1536), "0x600 (1.5 K)")
        self.assertEqual(Utils.human_size(1048576), "0x100000 (1 M)")
        self.assertEqual(Utils.human_size(1572864), "0x180000 (1.5 M)")

if __name__ == '__main__':
    unittest.main()
