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
class NullUtil(object):
    instance = None

    def _init_fields(self):
        self.NULL_OBJECT = object()
        self.NULL_CLASS = type(self.NULL_OBJECT)
        self.NULL_OBJECT_ARRAY = [None] * (0)
        self.NULL_CHAR_ARRAY = ['\0'] * (0)
        self.NULL_BYTE_ARRAY = [0] * (0)
        self.NULL_SHORT_ARRAY_ARRAY = [[0] * (0) for _ in range(0)]
        self.NULL_INT_ARRAY = [0] * (0)
        self.NULL_INT_ARRAY_ARRAY = [[0] * (0) for _ in range(0)]
        self.NULL_INT_ARRAY_ARRAY_ARRAY = [[[0] * (0) for _ in range(0)] for _ in range(0)]
        self.NULL_FLOAT_ARRAY = [0.0] * (0)

    def __init__(self):
        NullUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return NullUtil.instance
# from jsinterop.annotations.JsType import JsType


def _NullUtil_instance():
    return NullUtil()

lazy_static(NullUtil, "instance", _NullUtil_instance)

