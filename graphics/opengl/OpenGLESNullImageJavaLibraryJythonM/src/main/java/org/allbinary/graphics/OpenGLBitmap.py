# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.platform.graphics.PlatformBitmapBase import PlatformBitmapBase


@java_inherited_overloads
class OpenGLBitmap(PlatformBitmapBase):
    def _java_defaults(self):
        vars(self).setdefault("bitmap", None)

    def _init_fields(self):
        if "bitmap" not in vars(self): self.bitmap = None
    

    @java_hints(bitmap="object")
    def __init__(self, bitmap):
        OpenGLBitmap._java_defaults(self)
        super(OpenGLBitmap, self).__init__()
        OpenGLBitmap._init_fields(self)
        self.bitmap = bitmap
    

    @java_hints(pixels="list[int]", offset="int", stride="int", x="int", y="int", width="int", height="int")
    def getPixels(self, pixels, offset, stride, x, y, width, height):
        pass
    

    @java_hints(pixels="list[int]", offset="int", stride="int", x="int", y="int", width="int", height="int")
    def setPixels(self, pixels, offset, stride, x, y, width, height):
        pass
    

    def recycle(self):
        pass


