# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.platform.graphics

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PlatformBitmapBase(object):
    NULL_PLATFORM_BITMAP_BASE = None

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        self.alpha = 255
        self.basicColor = BasicColorFactory.getInstance().NULL_COLOR

    def __init__(self):
        PlatformBitmapBase._init_fields(self)
    

    def getWidth(self):
        return 0
    

    def getHeight(self):
        return 0
    

    def getImage(self):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullImage import NullImage
        return NullImage.NULL_IMAGE
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory


def _PlatformBitmapBase_NULL_PLATFORM_BITMAP_BASE():
    return PlatformBitmapBase()

lazy_static(PlatformBitmapBase, "NULL_PLATFORM_BITMAP_BASE", _PlatformBitmapBase_NULL_PLATFORM_BITMAP_BASE)

