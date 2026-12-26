# -*- coding: utf-8 -*-
# Generated Code Do Not Modify

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class AppTest(object):
    

    def testAddition(self):
        from ab.org.junit.jupiter.api.Assertions import Assertions
        from ab.org.junit.jupiter.api.DisplayName import DisplayName
        from ab.org.junit.jupiter.api.Test import Test
        Assertions.assertEquals(2, 1 + 1)
    

    def testStringEquality(self):
        from ab.org.junit.jupiter.api.Assertions import Assertions
        from ab.org.junit.jupiter.api.DisplayName import DisplayName
        from ab.org.junit.jupiter.api.Test import Test
        expected = "Hello World!"
        actual = "Hello World!"
        Assertions.assertEquals(expected, actual)
    

    def testBooleanAssertions(self):
        from ab.org.junit.jupiter.api.Assertions import Assertions
        from ab.org.junit.jupiter.api.DisplayName import DisplayName
        from ab.org.junit.jupiter.api.Test import Test
        Assertions.assertTrue(True)
        Assertions.assertFalse(False)
# from org.junit.jupiter.api.Assertions import Assertions
# from org.junit.jupiter.api.DisplayName import DisplayName
# from org.junit.jupiter.api.Test import Test


