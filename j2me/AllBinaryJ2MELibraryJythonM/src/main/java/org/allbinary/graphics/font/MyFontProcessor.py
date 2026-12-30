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
# package org.allbinary.graphics.font

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class MyFontProcessor(object):
    instance = None

    def _init_fields(self):
        self.fontLoaded = False

    def __init__(self):
        MyFontProcessor._init_fields(self)
    

    @staticmethod
    @java_hints(font="Font")
    def defaultCharWidth(font):
        from ab.javax.microedition.lcdui.Font import Font
        return font.charWidth('C')
    

    @staticmethod
    @java_hints(font="Font", size="int")
    def defaultStringWidth(font, size):
        from ab.javax.microedition.lcdui.Font import Font
        return (_jw if [_jw for _jw in (MyFontProcessor.defaultCharWidth(font) * size,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    @staticmethod
    def getInstance():
        return MyFontProcessor.instance
    

    def isFontLoaded(self):
        return self.fontLoaded
    

    @java_hints(fontLoaded="bool")
    def setFontLoaded(self, fontLoaded):
        self.fontLoaded = fontLoaded
    

    @java_hints(graphics="Graphics")
    def process(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics


def _MyFontProcessor_instance():
    return MyFontProcessor()

lazy_static(MyFontProcessor, "instance", _MyFontProcessor_instance)

