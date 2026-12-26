# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.logic.math

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PrimitiveLongSingleton(object):
    instance = None

    def _init_fields(self):
        self.UNK = ['U', 'n', 'k']
        self.NUMBER_ARRAY = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
        self.NUMBER_CHAR_ARRAY = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
        self.NUMBER_CHAR_ARRAYS = [['0'], ['1'], ['2'], ['3'], ['4'], ['5'], ['6'], ['7'], ['8'], ['9']]
        self.ZERO = [self.NUMBER_CHAR_ARRAY[0]]

    def __init__(self):
        PrimitiveLongSingleton._init_fields(self)
    

    @staticmethod
    def getInstance():
        return PrimitiveLongSingleton.instance
    

    # throws Exception
    @java_hints(numberAsChar="str")
    def getNumberFromChar(self, numberAsChar):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        size = len(self.NUMBER_CHAR_ARRAY)
        for index in range(0, size):
            if self.NUMBER_CHAR_ARRAY[index] == numberAsChar:
                return self.NUMBER_ARRAY[index]
        raise Exception(unicode(StringMaker().append("numberAsChar was not in array: ").appendchar(numberAsChar)))
# from org.allbinary.logic.string.StringMaker import StringMaker


def _PrimitiveLongSingleton_instance():
    return PrimitiveLongSingleton()

lazy_static(PrimitiveLongSingleton, "instance", _PrimitiveLongSingleton_instance)

