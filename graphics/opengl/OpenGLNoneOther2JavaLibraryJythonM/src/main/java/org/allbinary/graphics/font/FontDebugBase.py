# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.font

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


#OpenGLNoneOther2JavaLibrary
class FontDebugBase(object):
    instanceBase = None

    def _init_fields(self):
        self.SET_FONT = "setFont"

    def __init__(self):
        FontDebugBase._init_fields(self)
    

    @staticmethod
    def getInstance():
        return FontDebugBase.instanceBase
    

    @java_hints(currentFont="Font", convertedTextSize="float", displayMetrics="object", stringBuffer="StringMaker")
    def debugMetrics(self, currentFont, convertedTextSize, displayMetrics, stringBuffer):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        pass
    

    @java_hints(densityDpi="int", stringBuffer="StringMaker")
    def debugDpi(self, densityDpi, stringBuffer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        pass
    

    @java_hints(currentFont="Font", convertedTextSize="float", longestDimensionTotalPixels="int", stringBuffer="StringMaker")
    def debugDimension(self, currentFont, convertedTextSize, longestDimensionTotalPixels, stringBuffer):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        pass
# from javax.microedition.lcdui.Font import Font
# from org.allbinary.logic.string.StringMaker import StringMaker


def _FontDebugBase_instanceBase():
    return FontDebugBase()

lazy_static(FontDebugBase, "instanceBase", _FontDebugBase_instanceBase)

