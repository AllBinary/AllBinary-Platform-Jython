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
# package org.allbinary.logic.java.bool

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BooleanUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        self.tsUtil = TsUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return BooleanUtil.instance
    

    def __init__(self):
        BooleanUtil._init_fields(self)
    

    # throws Exception
    @java_hints(booleanString="str")
    def getFromString(self, booleanString):
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        stringValidationUtil = StringValidationUtil.getInstance()
        booleanFactory = BooleanFactory.getInstance()
        if stringValidationUtil.isEmpty(booleanString):
            return False
        booleanStringLowerCase = booleanString.lower()
        if ((booleanStringLowerCase > booleanFactory.TRUE_STRING) - (booleanStringLowerCase < booleanFactory.TRUE_STRING)) == 0:
            return True
        elif ((booleanStringLowerCase > booleanFactory.FALSE_STRING) - (booleanStringLowerCase < booleanFactory.FALSE_STRING)) == 0:
            return False
        else:
            raise Exception("Invalid booleanString - Must be true or false")
    

    # throws Exception
    @java_hints(booleanString="str")
    def isStringBoolean(self, booleanString):
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        booleanFactory = BooleanFactory.getInstance()
        booleanStringLowerCase = booleanString.lower()
        if java_compare_to(booleanStringLowerCase, booleanFactory.TRUE_STRING) == 0 or java_compare_to(booleanStringLowerCase, booleanFactory.FALSE_STRING) == 0:
            return True
        return False
    

    @java_hints(booleanArray="list[bool]")
    def toStringFromBooleanArray(self, booleanArray):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringMaker = StringMaker()
        size = len(booleanArray)
        for index in range(0, size):
            stringMaker.appendboolean(booleanArray[index])
        return unicode(stringMaker)
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil


def _BooleanUtil_instance():
    return BooleanUtil()

lazy_static(BooleanUtil, "instance", _BooleanUtil_instance)

