# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.logic

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


#ActualPlatform
class StdUtil(object):
    instance = None

    def _init_fields(self):
        self.EMPTY_VECTOR = self.createVector()
        self.NULL_TABLE = self.createHashtable()
        self.NULL_MAP = self.createHashMap()

    def __init__(self):
        StdUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return StdUtil.instance
    

    def createStack(self):
        from ab.org.allbinary.util.ABStack import ABStack
        return ABStack()
    

    def createVector(self):
        from ab.org.allbinary.util.ABVector import ABVector
        return ABVector()
    

    def createHashtable(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return ABHashtable()
    

    def createHashMap(self):
        from ab.org.allbinary.util.ABHashMap import ABHashMap
        return ABHashMap()
# from jsinterop.annotations.JsType import JsType
# from jsinterop.annotations.JsProperty import JsProperty
# from jsinterop.annotations.JsMethod import JsMethod
# from org.allbinary.util.ABHashMap import ABHashMap
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.ABStack import ABStack
# from org.allbinary.util.ABVector import ABVector


def _StdUtil_instance():
    return StdUtil()

lazy_static(StdUtil, "instance", _StdUtil_instance)

