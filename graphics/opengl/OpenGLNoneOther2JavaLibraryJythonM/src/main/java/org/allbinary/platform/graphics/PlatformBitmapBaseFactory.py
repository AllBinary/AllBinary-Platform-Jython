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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class PlatformBitmapBaseFactory(object):
    NULL_PLATFORM_BITMAP_BASE_FACTORY = None
    

    def createBitmap(self, image):
        from ab.org.allbinary.platform.graphics.PlatformBitmapBase import PlatformBitmapBase
        from ab.javax.microedition.lcdui.Image import Image
        return PlatformBitmapBase.NULL_PLATFORM_BITMAP_BASE
# from javax.microedition.lcdui.Image import Image


def _PlatformBitmapBaseFactory_NULL_PLATFORM_BITMAP_BASE_FACTORY():
    return PlatformBitmapBaseFactory()

lazy_static(PlatformBitmapBaseFactory, "NULL_PLATFORM_BITMAP_BASE_FACTORY", _PlatformBitmapBaseFactory_NULL_PLATFORM_BITMAP_BASE_FACTORY)

