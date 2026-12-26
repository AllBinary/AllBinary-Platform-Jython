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
# package org.allbinary.emulator.device

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.emulator.device.TrueTypeFontUtilBase import TrueTypeFontUtilBase


@java_inherited_overloads
class TrueTypeFontUtil(TrueTypeFontUtilBase):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("fontImage", None)

    def _init_fields(self):
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        self.fontImage = OpenGLESImage.NULL_OPENGL_IMAGE
    

    @staticmethod
    def getInstance():
        return TrueTypeFontUtil.instance
    

    def __init__(self):
        TrueTypeFontUtil._java_defaults(self)
        super(TrueTypeFontUtil, self).__init__(1)
        TrueTypeFontUtil._init_fields(self)
    

    @java_hints(textureSize="int")
    def getAsTextureSize(self, textureSize):
        raise RuntimeError()
    

    @java_hints(cellSize="int")
    def getCellSize(self, cellSize):
        raise RuntimeError()
    

    @java_hints(filename="str", fontSize="int", cellSize="int", basicColor="BasicColor")
    def getFontBitmap(self, filename, fontSize, cellSize, basicColor):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        raise RuntimeError()
    

    def saveFontAtlasAsFile(self):
        pass
    

    @java_hints(gl="GL10", filename="str", cellSize="int", basicColor="BasicColor")
    def getFontBitmapGL(self, gl, filename, cellSize, basicColor):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        raise RuntimeError()
    

    @java_hints(filename="str", fontSize="int")
    def getFontWidths(self, filename, fontSize):
        raise RuntimeError()
# from javax.microedition.khronos.opengles.GL10 import GL10
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage


def _TrueTypeFontUtil_instance():
    return TrueTypeFontUtil()

lazy_static(TrueTypeFontUtil, "instance", _TrueTypeFontUtil_instance)

