import unittest
import sphere

class sphereTest(unittest.TestCase):

    #these need to be updated for a sphere
    def test_volume1(self):
        assert(sphere.volume(3) == 113.09734)

    def test_volume2(self):
        assert(sphere.volume(6) == 904.77868)

    def test_volume3(self):
        assert(sphere.volume(0) == 0)

    #failing test
    #def test_volume3(self):
        #assert(sphere.volume(10,1000) == ??)


if __name__ == '__main__':
    unittest.main()