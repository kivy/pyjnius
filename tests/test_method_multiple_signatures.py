import unittest
from jnius.reflect import autoclass


class MultipleSignature(unittest.TestCase):

    def test_multiple_constructors(self):
        String = autoclass('java.lang.String')
        self.assertIsNotNone(String('Hello World'))
        self.assertIsNotNone(String(list('Hello World')))
        self.assertIsNotNone(String(list('Hello World'), 3, 5))

    def test_multiple_methods(self):
        String = autoclass('java.lang.String')
        s = String('hello')
        self.assertEqual(s.getBytes(), [104, 101, 108, 108, 111])
        self.assertEqual(s.getBytes('utf8'), [104, 101, 108, 108, 111])
        self.assertEqual(s.indexOf(ord('e')), 1)
        self.assertEqual(s.indexOf(ord('e'), 2), -1)

    def test_multiple_constructors_varargs(self):
        VariableArgConstructors = autoclass('org.jnius.VariableArgConstructors')
        c1 = VariableArgConstructors(1, 'var2', 42, None, 4)
        self.assertEqual(c1.constructorUsed, 1)
        c2 = VariableArgConstructors(1, 'var2', None, 4)
        self.assertEqual(c2.constructorUsed, 2)

    def test_multiple_methods_no_args(self):
        MultipleMethods = autoclass('org.jnius.MultipleMethods')
        self.assertEqual(MultipleMethods.resolve(), 'resolved no args')

    def test_multiple_methods_one_arg(self):
        MultipleMethods = autoclass('org.jnius.MultipleMethods')
        self.assertEqual(MultipleMethods.resolve('arg'), 'resolved one arg')

    def test_multiple_methods_two_args(self):
        MultipleMethods = autoclass('org.jnius.MultipleMethods')
        self.assertEqual(MultipleMethods.resolve('one', 'two'), 'resolved two args')

    def test_multiple_methods_two_string_and_an_integer(self):
        MultipleMethods = autoclass('org.jnius.MultipleMethods')
        self.assertEqual(MultipleMethods.resolve('one', 'two', 1), 'resolved two string and an integer')

    def test_multiple_methods_two_string_and_two_integers(self):
        MultipleMethods = autoclass('org.jnius.MultipleMethods')
        self.assertEqual(MultipleMethods.resolve('one', 'two', 1, 2), 'resolved two string and two integers')

    def test_multiple_methods_varargs(self):
        MultipleMethods = autoclass('org.jnius.MultipleMethods')
        self.assertEqual(MultipleMethods.resolve(1, 2, 3), 'resolved varargs')

    def test_multiple_methods_two_args_and_varargs(self):
        MultipleMethods = autoclass('org.jnius.MultipleMethods')
        self.assertEqual(MultipleMethods.resolve('one', 'two', 1, 2, 3), 'resolved two args and varargs')

    def test_multiple_methods_one_int_one_small_long_and_a_string(self):
        MultipleMethods = autoclass('org.jnius.MultipleMethods')
        self.assertEqual(MultipleMethods.resolve(
            1, 1, "one"), "resolved one int, one long and a string")

    def test_multiple_methods_one_int_one_actual_long_and_a_string(self):
        MultipleMethods = autoclass('org.jnius.MultipleMethods')
        self.assertEqual(MultipleMethods.resolve(
            1, 2 ** 63 - 1, "one"), "resolved one int, one long and a string")

    def test_multiple_methods_interface_arg(self):
        # init(int, Key) and init(int, Certificate) both take two arguments,
        # SecretKeySpec only implements Key
        Cipher = autoclass('javax.crypto.Cipher')
        SecretKeySpec = autoclass('javax.crypto.spec.SecretKeySpec')
        cipher = Cipher.getInstance('AES/ECB/PKCS5Padding')
        key = SecretKeySpec([0] * 16, 'AES')

        cipher.init(Cipher.ENCRYPT_MODE, key)
        encrypted = cipher.doFinal(b'hello')
        cipher.init(Cipher.DECRYPT_MODE, key)
        self.assertEqual(bytes(cipher.doFinal(encrypted)), b'hello')

    def test_multiple_constructors_superclass_arg(self):
        # Scanner has constructors for InputStream, Readable, File, Path...
        ByteArrayInputStream = autoclass('java.io.ByteArrayInputStream')
        StringReader = autoclass('java.io.StringReader')
        Scanner = autoclass('java.util.Scanner')
        self.assertEqual(Scanner(ByteArrayInputStream(b'hello')).next(), 'hello')
        self.assertEqual(Scanner(StringReader('hello')).next(), 'hello')

    def test_multiple_methods_not_assignable_scores_last(self):
        # an int is a better match for int than for double, but a HashSet
        # can't be passed as a List
        MultipleMethods = autoclass('org.jnius.MultipleMethods')
        HashSet = autoclass('java.util.HashSet')
        self.assertEqual(
            MultipleMethods.resolveCollection(HashSet(), 1),
            'resolved one set and a double')
