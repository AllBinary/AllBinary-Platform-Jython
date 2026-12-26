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
# package org.allbinary.logic.java.anyType.clazz

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class ClassUtil(object):
    

    def __init__(self):
        pass
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(anyType="object", lineBreak="str")
    def viewAll_j2_1(anyType, lineBreak):
        if anyType is not None:
            return ClassUtil.viewAll(type(anyType), lineBreak)
        else:
            return "Object Null"
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(myClass="type", lineBreak="str")
    def viewAll_j2_2(myClass, lineBreak):
        from ab.org.allbinary.logic.java.anyType.ConstructorUtil import ConstructorUtil
        from ab.org.allbinary.logic.java.anyType.InterfaceUtil import InterfaceUtil
        from ab.org.allbinary.logic.java.anyType.MethodUtil import MethodUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        if myClass is not None:
            stringBuffer = StringMaker()
            classes = myClass.getClasses()
            stringBuffer.append(lineBreak)
            stringBuffer.append("Class: ")
            stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(myClass))
            stringBuffer.append(" uses ")
            stringBuffer.appendint(len(classes))
            stringBuffer.append(" other classes")
            stringBuffer.append(lineBreak)
            stringBuffer.append(lineBreak)
            stringBuffer.append("Classes: ")
            stringBuffer.append(lineBreak)
            for index in range(0, len(classes)):
                stringBuffer.append("Class: ")
                stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(classes[index]))
                stringBuffer.append(lineBreak)
            stringBuffer.append(InterfaceUtil.viewAll(myClass, lineBreak))
            stringBuffer.append(lineBreak)
            stringBuffer.append(ConstructorUtil.viewAll(myClass, lineBreak))
            stringBuffer.append(lineBreak)
            stringBuffer.append(MethodUtil.viewAll(myClass, lineBreak))
            return unicode(stringBuffer)
        else:
            return "Class Null"

    @staticmethod
    def viewAll(*args):
        if len(args) == 2 and True and not isinstance(args[0], (basestring, list, int, long, float)) and (args[1] is None or isinstance(args[1], basestring)):
            return ClassUtil.viewAll_j2_2(*args)
        if len(args) == 2:
            return ClassUtil.viewAll_j2_1(*args)
        return getattr(ClassUtil, "viewAll_j" + unicode(len(args)))(*args)
# from org.allbinary.logic.java.anyType.ConstructorUtil import ConstructorUtil
# from org.allbinary.logic.java.anyType.InterfaceUtil import InterfaceUtil
# from org.allbinary.logic.java.anyType.MethodUtil import MethodUtil
# from org.allbinary.logic.string.StringMaker import StringMaker


