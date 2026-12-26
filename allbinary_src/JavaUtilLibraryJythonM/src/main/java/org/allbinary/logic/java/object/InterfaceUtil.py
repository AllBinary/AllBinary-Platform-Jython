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
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int


class InterfaceUtil(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(myClass="type", lineBreak="str")
    def viewAll(myClass, lineBreak):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        interfaces = myClass.getInterfaces()
        stringBuffer.append(lineBreak)
        stringBuffer.append("Interfaces: ")
        stringBuffer.append(lineBreak)
        for index in range(0, len(interfaces)):
            stringBuffer.append("Interface: ")
            stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(interfaces[index]))
            stringBuffer.append(lineBreak)
        return unicode(stringBuffer)
    

    @staticmethod
    @java_hints(interfaceName="str", interfaces="list[type]")
    def getClass(interfaceName, interfaces):
        if interfaceName is not None and interfaces is not None and len(interfaces) > 0:
            for index in range(0, len(interfaces)):
                if __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(interfaces[index]).find(interfaceName) >= 0:
                    return interfaces[index]
        return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(clazz="type", anyType="object")
    def isImplemented_j2_1(clazz, anyType):
        classes = type(anyType).getInterfaces()
        for index in range(0, len(classes)):
            if java_compare_to(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(clazz), __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(classes[index])) == 0:
                return True
        return False
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(className="str", anyType="object")
    def isImplemented_j2_2(className, anyType):
        classes = type(anyType).getInterfaces()
        for index in range(0, len(classes)):
            if __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(classes[index]).find(className) == 0:
                return True
        return False

    @staticmethod
    def isImplemented(*args):
        if len(args) == 2 and True and not isinstance(args[0], (basestring, list, int, long, float)):
            return InterfaceUtil.isImplemented_j2_1(*args)
        if len(args) == 2:
            return InterfaceUtil.isImplemented_j2_2(*args)
        return getattr(InterfaceUtil, "isImplemented_j" + unicode(len(args)))(*args)
    

    @staticmethod
    @java_hints(clazz="type", anyType="object")
    def isImplementedView(clazz, anyType):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        classes = type(anyType).getInterfaces()
        stringBuffer.append("isImplementedView: \n")
        for index in range(0, len(classes)):
            stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(clazz))
            stringBuffer.append(" should be = ")
            stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(classes[index]))
            stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(classes[index]))
            stringBuffer.append(CommonSeps.getInstance().NEW_LINE)
        return unicode(stringBuffer)
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


