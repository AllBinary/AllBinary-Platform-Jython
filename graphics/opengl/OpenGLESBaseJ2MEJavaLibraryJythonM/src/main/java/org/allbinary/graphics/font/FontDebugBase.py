# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.font

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


#OpenGLESBaseJ2MEJavaLibrary
class FontDebugBase(object):
    instanceBase = None

    def _init_fields(self):
        self.SET_FONT = "setFont"

    def __init__(self):
        FontDebugBase._init_fields(self)
    

    @staticmethod
    def getInstance():
        return FontDebugBase.instanceBase
    

    def debugMetrics(self, currentFont, convertedTextSize, displayMetrics, stringBuffer):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        pass
    

    def debugDpi(self, densityDpi, stringBuffer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        pass
    

    def debugDimension(self, currentFont, convertedTextSize, longestDimensionTotalPixels, stringBuffer):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        pass
# from javax.microedition.lcdui.Font import Font
# from org.allbinary.logic.string.StringMaker import StringMaker


def _FontDebugBase_instanceBase():
    return FontDebugBase()

lazy_static(FontDebugBase, "instanceBase", _FontDebugBase_instanceBase)

