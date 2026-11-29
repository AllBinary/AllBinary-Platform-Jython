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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class MyFontProcessor(object):
    instance = None
    

    @staticmethod
    def defaultCharWidth(font):
        from ab.javax.microedition.lcdui.Font import Font
        return font.charWidth('C')
    

    @staticmethod
    def defaultStringWidth(font, size):
        from ab.javax.microedition.lcdui.Font import Font
        return MyFontProcessor.defaultCharWidth(font) * size
    

    @staticmethod
    def getInstance():
        return MyFontProcessor.instance
    

    def process(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics


def _MyFontProcessor_instance():
    return MyFontProcessor()

lazy_static(MyFontProcessor, "instance", _MyFontProcessor_instance)

