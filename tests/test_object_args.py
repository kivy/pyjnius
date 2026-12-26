'''
Check various function arguments to be properly passed to Java function
as an Object that is not `null` except `None` itself.
'''

import unittest
from jnius import autoclass, JavaException


ObjectArgument = autoclass('org.jnius.ObjectArgument')


class ArgumentsTest(unittest.TestCase):
    '''
    Tests for function arguments.
    '''

    def test_argument_none(self):
        '''
        Converts Python None to java.lang.Object.
        '''
        self.assertEqual(ObjectArgument.checkObject(None), -1)

    def test_argument_emptylist(self):
        '''
        Converts Python list to java.lang.Object.
        '''
        self.assertEqual(ObjectArgument.checkObject([]), 0)

    def test_argument_emptytuple(self):
        '''
        Converts Python tuple to java.lang.Object.
        '''
        self.assertEqual(ObjectArgument.checkObject(()), 0)

    def test_argument_list_emptylist(self):
        '''
        Converts Python list to java.lang.Object.
        '''
        self.assertEqual(ObjectArgument.checkObject([[], ]), 0)

    def test_argument_tuple_emptytuple(self):
        '''
        Converts Python tuple to java.lang.Object.
        '''
        self.assertEqual(ObjectArgument.checkObject(((), )), 0)

    def test_argument_list_none(self):
        '''
        Converts Python list to java.lang.Object.
        '''
        self.assertEqual(ObjectArgument.checkObject([None, ]), 0)

    def test_argument_tuple_none(self):
        '''
        Converts Python tuple to java.lang.Object.
        '''
        self.assertEqual(ObjectArgument.checkObject((None, )), 0)

    def test_argument_emptyunicode(self):
        '''
        Converts Python unicode to java.lang.Object.
        '''
        self.assertEqual(ObjectArgument.checkObject(''), 0)

    def test_argument_emptybytes(self):
        '''
        Converts Python bytes to Java String.
        '''
        self.assertEqual(ObjectArgument.checkObject(b''), 0)

    def test_object_varargs_numbers(self):
        '''
        Boxes Python numbers in a java.lang.Object[].
        '''
        Arrays = autoclass('java.util.Arrays')
        String = autoclass('java.lang.String')

        numbers = Arrays.asList(1, 2)
        self.assertEqual([numbers.get(0), numbers.get(1)], [1, 2])
        self.assertEqual(Arrays.asList(1.5, 2.5).get(1), 2.5)
        self.assertEqual(String.format('%d %s', 1, 'a'), '1 a')
        self.assertEqual(String.format('%s %d', 'a', 1), 'a 1')
        self.assertEqual(String.format('%s %d', None, 1), 'null 1')

    def test_object_array_nested_list(self):
        '''
        Keeps the most precise array type for a list in a java.lang.Object[].
        '''
        Arrays = autoclass('java.util.Arrays')
        items = [1, [2, 3], ['a', 'b'], 'c']

        self.assertEqual(
            Arrays.deepToString(items), '[1, [2, 3], [a, b], c]')
        self.assertEqual(items, [1, [2, 3], ['a', 'b'], 'c'])
        self.assertEqual(Arrays.asList([1, 2], [3]).get(0), [1, 2])


if __name__ == '__main__':
    unittest.main()
