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
# package org.allbinary.graphics.color

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class BasicColor(object):

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "value" not in vars(self): self.value = 0
        if "redComponent" not in vars(self): self.redComponent = 0.0
        if "greenComponent" not in vars(self): self.greenComponent = 0.0
        if "blueComponent" not in vars(self): self.blueComponent = 0.0
        if "alphaComponent" not in vars(self): self.alphaComponent = 0.0
        if "red" not in vars(self): self.red = 0
        if "green" not in vars(self): self.green = 0
        if "blue" not in vars(self): self.blue = 0
        if "alpha" not in vars(self): self.alpha = 0
    

    @java_hints(alphaValue="int", value="int", name="str")
    def __init__(self, alphaValue, value, name):
        from ab.org.allbinary.graphics.color.BasicColorUtil import BasicColorUtil
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        BasicColor._init_fields(self)
        self.name = name
        tempValue = 0
        basicColorUtil = BasicColorUtil.getInstance()
        if basicColorUtil.isAlpha:
            if basicColorUtil.ffOpaque:
                tempValue = alphaValue | value
            else:
                tempValue = 0x00000000 | value
        else:
            tempValue = value
        alphaInt = ((int(tempValue) >> (int(24) & 31)) & 255)
        self.alpha = ((int(alphaInt) + 32768) % 65536 - 32768)
        self.alphaComponent = (float(alphaInt)) / 255.0
        redInt = ((int(tempValue) >> (int(16) & 31)) & 255)
        self.red = ((int(redInt) + 32768) % 65536 - 32768)
        self.redComponent = (float(redInt)) / 255.0
        greenInt = ((int(tempValue) >> (int(8) & 31)) & 255)
        self.green = ((int(greenInt) + 32768) % 65536 - 32768)
        self.greenComponent = (float(greenInt)) / 255.0
        blueInt = ((tempValue) & 255)
        self.blue = ((int(blueInt) + 32768) % 65536 - 32768)
        self.blueComponent = (float(blueInt)) / 255.0
        self.value = tempValue
    

    def intValue(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.value
    __int__ = intValue
    

    def toInt(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.value
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.jsinterop.annotations.JsMethod import JsMethod
        stringBuffer = StringMaker()
        stringBuffer.append("BasicColor: ")
        stringBuffer.append("Alpha: ")
        stringBuffer.appendshort(self.alpha)
        stringBuffer.append(" Red: ")
        stringBuffer.appendshort(self.red)
        stringBuffer.append(" Green: ")
        stringBuffer.appendshort(self.green)
        stringBuffer.append(" Blue: ")
        stringBuffer.appendshort(self.blue)
        stringBuffer.append(" Value: ")
        stringBuffer.appendint(self.value)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
    

    def getName(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.name
    

    def getRedComponent(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.redComponent
    

    def getGreenComponent(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.greenComponent
    

    def getBlueComponent(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.blueComponent
    

    def getAlphaComponent(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.alphaComponent
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.string.StringMaker import StringMaker
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor
# from jsinterop.annotations.JsProperty import JsProperty


