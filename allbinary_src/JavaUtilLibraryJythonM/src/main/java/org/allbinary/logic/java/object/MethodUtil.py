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
# package org.allbinary.logic.java.anyType

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class MethodUtil(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(myClass="type", lineBreak="str")
    def viewAll(myClass, lineBreak):
        from ab.org.allbinary.logic.java.anyType.ParamsUtil import ParamsUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        method = myClass.getMethods()
        stringBuffer.append("Methods: ")
        stringBuffer.append(lineBreak)
        for index in range(0, len(method)):
            stringBuffer.append(method[index].getReturnType().getName())
            stringBuffer.append(" ")
            stringBuffer.append(method[index].getName())
            stringBuffer.append("(")
            ParamsUtil.viewParams(method[index].getParameterTypes())
            stringBuffer.append(")")
            stringBuffer.append(lineBreak)
        return unicode(stringBuffer)
# from java.lang.reflect.Method import Method
# from org.allbinary.logic.string.StringMaker import StringMaker


