# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.platform.graphics.PlatformBitmapBase import PlatformBitmapBase


@java_inherited_overloads
class OpenGLBitmap(PlatformBitmapBase):
    def _java_defaults(self):
        vars(self).setdefault("bitmap", None)

    def _init_fields(self):
        if "bitmap" not in vars(self): self.bitmap = None
    

    def __init__(self, bitmap):
        OpenGLBitmap._java_defaults(self)
        from ab.android.graphics.Bitmap import Bitmap
        super(OpenGLBitmap, self).__init__()
        OpenGLBitmap._init_fields(self)
        self.bitmap = bitmap
    

    def getPixels(self, pixels, offset, stride, x, y, width, height):
        self.bitmap.getPixels(pixels, offset, stride, x, y, width, height)
    

    def setPixels(self, pixels, offset, stride, x, y, width, height):
        self.bitmap.setPixels(pixels, offset, stride, x, y, width, height)
    

    def getWidth(self):
        return self.bitmap.getWidth()
    

    def getHeight(self):
        return self.bitmap.getHeight()
    

    def recycle(self):
        self.bitmap.recycle()
# from android.graphics.Bitmap import Bitmap


