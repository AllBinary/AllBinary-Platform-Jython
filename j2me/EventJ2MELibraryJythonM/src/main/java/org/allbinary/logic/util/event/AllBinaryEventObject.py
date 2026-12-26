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
# package org.allbinary.logic.util.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AllBinaryEventObject(object):
    NULL_EVENT = None

    def _init_fields(self):
        if "source" not in vars(self): self.source = None
    

    @java_hints(anyType="object")
    def __init__(self, anyType):
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        AllBinaryEventObject._init_fields(self)
        self.source = anyType
    

    def getSource(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.source
    

    @java_hints(source="object")
    def setSource(self, source):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.source = source
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.NullUtil import NullUtil
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor
# from jsinterop.annotations.JsProperty import JsProperty


def _AllBinaryEventObject_NULL_EVENT():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return AllBinaryEventObject(NullUtil.getInstance().NULL_OBJECT)

lazy_static(AllBinaryEventObject, "NULL_EVENT", _AllBinaryEventObject_NULL_EVENT)

