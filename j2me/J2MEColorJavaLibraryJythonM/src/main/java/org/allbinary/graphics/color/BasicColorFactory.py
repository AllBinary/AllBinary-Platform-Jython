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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicColorFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.NULL_COLOR = self.createInstanceARGB(255, 255, 255, 255, "null color")
        self.TAN = self.createInstance(0xE9D8B5)
        self.SKIN_PINK = self.createInstance(0xFDCECE)
        self.RED = self.createInstanceAN(BasicColorUtil.getInstance().ALPHA, 0xFF0000, "red")
        self.LIGHT_RED = self.createInstanceAN(BasicColorUtil.getInstance().ALPHA, 0xFFA0A0, "light red")
        self.DARK_GREEN = self.createInstance(0x00FF00)
        self.GREEN = self.createInstanceAN(BasicColorUtil.getInstance().ALPHA, 0x00DD00, "green")
        self.LIGHT_GREEN = self.createInstance(0x007700)
        self.PURPLE = self.createInstanceAN(BasicColorUtil.getInstance().ALPHA, 0x400040, "purple")
        self.BLUE = self.createInstanceAN(BasicColorUtil.getInstance().ALPHA, 0x0000FF, "blue")
        self.LIGHT_BLUE = self.createInstance(0x00aaff)
        self.VERY_LIGHT_BLUE = self.createInstance(0x000033)
        self.PUCE = self.createInstance(0xFF00AA)
        self.AQUA = self.createInstance(0x00FFFF)
        self.YELLOW = self.createInstanceAN(BasicColorUtil.getInstance().ALPHA, 0xFFFF00, "yellow")
        self.PINK = self.createInstance(0xFF00FF)
        self.BLACK = self.createInstanceAN(BasicColorUtil.getInstance().ALPHA, 0x000000, "black")
        self.GREY = self.createInstanceAN(BasicColorUtil.getInstance().ALPHA, 0xAAAAAA, "grey")
        self.LIGHT_GREY = self.createInstance(0xC0C0C0)
        self.DARK_GREY = self.createInstance(0x404040)
        self.ORANGE = self.createInstance(0xe07718)
        self.BROWN = self.createInstance(0x956B00)
        self.WHITE = self.createInstance(0xFFFFFF)
        self.TRANSPARENT_COLOR = self.createInstanceAN(0x00000000, 0x000000, StringUtil.getInstance().EMPTY_STRING)
        self.TRANSPARENT_GREY = self.createInstanceAN(0x52000000, 0xECECEC, StringUtil.getInstance().EMPTY_STRING)
        self.TRANSPARENT_BLACK = self.createInstanceAN(0x52000000, 0x000000, StringUtil.getInstance().EMPTY_STRING)
        self.TRANSPARENT_RED = self.createInstanceAN(0x52000000, 0xFF0000, StringUtil.getInstance().EMPTY_STRING)
        self.CLEAR_COLOR = self.BLACK
        self.BORDER_COLOR = self.WHITE

    def __init__(self):
        BasicColorFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return BasicColorFactory.instance
    

    @java_hints(value="int")
    def createInstance(self, value):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.color.BasicColorUtil import BasicColorUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return BasicColor(BasicColorUtil.getInstance().ALPHA, value, StringUtil.getInstance().EMPTY_STRING)
    

    @java_hints(alphaValue="int", value="int")
    def createInstanceA(self, alphaValue, value):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return BasicColor(alphaValue, value, StringUtil.getInstance().EMPTY_STRING)
    

    @java_hints(alphaValue="int", value="int", name="str")
    def createInstanceAN(self, alphaValue, value, name):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return BasicColor(alphaValue, value, name)
    

    @java_hints(alphaValue="int", r="int", g="int", b="int", name="str")
    def createInstanceARGB(self, alphaValue, r, g, b, name):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.jsinterop.annotations.JsMethod import JsMethod
        ALPHA_MASK = (0xFF000000 - 0x100000000)
        return BasicColor(alphaValue, (_jw if [_jw for _jw in (((((((alphaValue) << ((24) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) & ALPHA_MASK) + ((((((r) << ((16) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) & 0x00FF0000) + ((((((g) << ((8) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) & 0x0000FF00) + (b & 0x000000FF),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), StringUtil.getInstance().EMPTY_STRING)
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.string.StringUtil import StringUtil
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsProperty import JsProperty
from ab.org.allbinary.graphics.color.BasicColorUtil import BasicColorUtil


def _BasicColorFactory_instance():
    return BasicColorFactory()

lazy_static(BasicColorFactory, "instance", _BasicColorFactory_instance)

