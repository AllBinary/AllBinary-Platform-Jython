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
# package org.allbinary.logic.java.number

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class LongUtil(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(end="str")
    def fillIn(end):
        from ab.org.allbinary.logic.java.number.LongData import LongData
        from ab.org.allbinary.logic.java.number.LongData import LongData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        frameStringBuffer = StringMaker()
        if frameStringBuffer.length() < LongData.MAX_LONG_LENGTH:
            commonPhoneStrings = CommonPhoneStrings.getInstance()
            size = (_jw if [_jw for _jw in (LongData.MAX_LONG_LENGTH - frameStringBuffer.length(),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            for index in range(0, size):
                frameStringBuffer.append(commonPhoneStrings.ZERO)
        frameStringBuffer.append(end)
        return unicode(frameStringBuffer)
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings


