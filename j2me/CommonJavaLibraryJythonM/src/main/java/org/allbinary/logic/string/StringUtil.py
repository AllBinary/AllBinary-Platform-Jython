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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class StringUtil(object):
    instance = None

    def _init_fields(self):
        self.INIT_STRING = unicode("")
        self.NULL_STRING = "null"
        self.EMPTY_STRING = ""
        self.ONE_EMPTY_STRING_ARRAY = [self.EMPTY_STRING]
        self.ONE_EMPTY_STRING_ARRAY_OF_ARRAYS = [[None] * (0) for _ in range(0)]
        self.stringArray = [None] * (0)
    

    @staticmethod
    def getInstance():
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return StringUtil.instance
    

    def __init__(self):
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        StringUtil._init_fields(self)
    

    def getNonNull(self, string):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return string
    

    def getArrayInstance(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.stringArray
    

    def count(self, string, aChar):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        count = 0
        size = len(string)
        for index in range(0, size):
            if string[index] == aChar:
                count += 1
        return count
    

    def toString(self, anyType):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if anyType is not None:
            return unicode(anyType)
        else:
            return self.NULL_STRING
# from jsinterop.annotations.JsType import JsType
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor
# from jsinterop.annotations.JsProperty import JsProperty


def _StringUtil_instance():
    return StringUtil()

lazy_static(StringUtil, "instance", _StringUtil_instance)

