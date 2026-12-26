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


class ConstructorUtil(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(myClass="type", lineBreak="str")
    def viewAll(myClass, lineBreak):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        constructor = myClass.getConstructors()
        stringBuffer.append("Constructors: ")
        stringBuffer.append(lineBreak)
        for index in range(0, len(constructor)):
            stringBuffer.append(ConstructorUtil.view(constructor[index], lineBreak))
        return unicode(stringBuffer)
    

    @staticmethod
    @java_hints(constructor="Constructor", lineBreak="str")
    def view(constructor, lineBreak):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        if constructor is not None:
            commonSeps = CommonSeps.getInstance()
            stringBuffer = StringMaker()
            stringBuffer.append(constructor.getName())
            classes = constructor.getParameterTypes()
            for index in range(0, len(classes)):
                stringBuffer.append(commonSeps.SPACE)
                stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(classes[index]))
                stringBuffer.append(commonSeps.COLON)
                stringBuffer.appendint(index)
            stringBuffer.append(lineBreak)
            return unicode(stringBuffer)
        else:
            return "Constructor Null"
# from java.lang.reflect.Constructor import Constructor
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


