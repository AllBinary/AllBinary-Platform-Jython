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
# package org.allbinary.image.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class OpenGLImageUtilBase(object):
    

    @java_hints(alphaBitmap="OpenGLBitmap", originalBitmap="OpenGLBitmap", index="int")
    def paint_j3(self, alphaBitmap, originalBitmap, index):
        from ab.org.allbinary.graphics.OpenGLBitmap import OpenGLBitmap
        raise RuntimeError()
    

    @java_hints(colorBitmap="OpenGLBitmap", originalBitmap="OpenGLBitmap", alpha="int", basicColor="BasicColor")
    def paint_j4(self, colorBitmap, originalBitmap, alpha, basicColor):
        from ab.org.allbinary.graphics.OpenGLBitmap import OpenGLBitmap
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        raise RuntimeError()

    def paint(self, *args):
        implementation = OpenGLImageUtilBase.__dict__.get("paint_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, OpenGLImageUtilBase)(*args)
        return super(OpenGLImageUtilBase, self).paint(*args)
    

    # throws IOException
    @java_hints(name="str")
    def createImage(self, name):
        from ab.org.allbinary.graphics.OpenGLBitmap import OpenGLBitmap
        raise RuntimeError()
    

    # throws IOException
    @java_hints(inputStream="InputStream")
    def createImageFromInputStream(self, inputStream):
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.graphics.OpenGLBitmap import OpenGLBitmap
        raise RuntimeError()
# from java.io.IOException import IOException
# from java.io.InputStream import InputStream
# from org.allbinary.graphics.OpenGLBitmap import OpenGLBitmap
# from org.allbinary.graphics.color.BasicColor import BasicColor


