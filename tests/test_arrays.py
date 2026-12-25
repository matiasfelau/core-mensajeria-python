import unittest

from sender import convert_array, convert_string

ELEMENTOS = ['Hola mundo', '{"mensaje":"Hola mundo"}']
MENSAJE = 'Hola mundo--!--##-->>DELIMITER<<--##--!--{"mensaje":"Hola mundo"}'


class TestArrays(unittest.TestCase):

    def test_convert_array(self):
        self.assertEqual(convert_array(ELEMENTOS), MENSAJE)

    def test_convert_string(self):
        self.assertEqual(convert_string(MENSAJE), ELEMENTOS)


if __name__ == '__main__':
    unittest.main()
