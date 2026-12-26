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
# package org.allbinary.logic.string

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static


class StringValidationUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        self.stringUtil = StringUtil.getInstance()
        self.tsUtil = TsUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return StringValidationUtil.instance
    

    def __init__(self):
        StringValidationUtil._init_fields(self)
    

    @java_hints(value="str")
    def containsSpaces(self, value):
        if value.find(' ') >= 0:
            return True
        return False
    

    @java_hints(value="str")
    def isNumber(self, value):
        numberOfDecimalPoints = 0
        for index in range(0, len(value)):
            digit = value[index]
            if not (self.isNumberFromChar(digit)) and digit != '.':
                return False
            if digit == '.':
                numberOfDecimalPoints = numberOfDecimalPoints + 1 if numberOfDecimalPoints != 2147483647 else -2147483648
                if numberOfDecimalPoints > 1:
                    return False
        return True
    

    @java_hints(digit="str")
    def isNumberFromChar(self, digit):
        if digit != '0' and digit != '1' and digit != '2' and digit != '3' and digit != '4' and digit != '5' and digit != '6' and digit != '7' and digit != '8' and digit != '9':
            return False
        return True
    

    @java_hints(value="str", min="int", max="int")
    def isValidRequired(self, value, min, max):
        if len(value) < min or len(value) > max:
            return False
        return True
    

    @java_hints(value="str", min="int", max="int")
    def isValidRequiredNumber(self, value, min, max):
        if self.isEmpty(value) or len(value) < min or len(value) > max:
            return False
        if not (self.isNumber(value)):
            return False
        return True
    

    @java_hints(value="str", min="int", max="int")
    def isValidNotRequired(self, value, min, max):
        if len(value) > 0:
            if len(value) < min or len(value) > max:
                return False
        return True
    

    @java_hints(value="str", min="int", max="int")
    def isValidNotRequiredNumber(self, value, min, max):
        if len(value) > 0:
            if ((value > self.stringUtil.NULL_STRING) - (value < self.stringUtil.NULL_STRING)) == 0 or len(value) < min or len(value) > max:
                return False
            if not (self.isNumber(value)):
                return False
        return True
    

    @java_hints(string="str")
    def isEmpty(self, string):
        if ((string > self.stringUtil.NULL_STRING) - (string < self.stringUtil.NULL_STRING)) != 0 and ((string > self.stringUtil.EMPTY_STRING) - (string < self.stringUtil.EMPTY_STRING)) != 0:
            return False
        else:
            return True
# from org.allbinary.TsUtil import TsUtil
from ab.org.allbinary.logic.string.StringUtil import StringUtil


def _StringValidationUtil_instance():
    return StringValidationUtil()

lazy_static(StringValidationUtil, "instance", _StringValidationUtil_instance)

