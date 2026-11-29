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
        super(OpenGLBitmap, self).__init__()
        OpenGLBitmap._init_fields(self)
        self.bitmap = bitmap
    

    def getPixels(self, pixels, offset, stride, x, y, width, height):
        pass
    

    def setPixels(self, pixels, offset, stride, x, y, width, height):
        pass
    

    def recycle(self):
        pass


