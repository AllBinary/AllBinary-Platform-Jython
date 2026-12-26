# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.platform.graphics.PlatformBitmapBase import PlatformBitmapBase


@java_inherited_overloads
class OpenGLBitmap(PlatformBitmapBase):
    def _java_defaults(self):
        vars(self).setdefault("image", None)

    def _init_fields(self):
        if "image" not in vars(self): self.image = None
    

    @java_hints(bitmap="object")
    def __init__(self, bitmap):
        OpenGLBitmap._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        super(OpenGLBitmap, self).__init__()
        OpenGLBitmap._init_fields(self)
        self.image = bitmap
    

    def getImage(self):
        from ab.javax.microedition.lcdui.Image import Image
        return self.image
    

    def getDepth(self):
        from ab.org.microemu.device.swt.SwtImmutableImage import SwtImmutableImage
        from ab.org.microemu.device.swt.SwtMutableImage import SwtMutableImage
        if java_predicate(self.image, "isMutable"):
            mutableImage = self.image
            return mutableImage.getDepth()
        else:
            immutableImage = self.image
            return immutableImage.getDepth()
    

    @java_hints(pixels="list[int]", offset="int", stride="int", x="int", y="int", width="int", height="int")
    def getPixels(self, pixels, offset, stride, x, y, width, height):
        from ab.org.microemu.device.swt.SwtImmutableImage import SwtImmutableImage
        from ab.org.microemu.device.swt.SwtMutableImage import SwtMutableImage
        if java_predicate(self.image, "isMutable"):
            mutableImage = self.image
            mutableImage.getRGB(pixels, offset, stride, x, y, width, height)
        else:
            immutableImage = self.image
            immutableImage.getRGB(pixels, offset, stride, x, y, width, height)
    

    @java_hints(pixels="list[int]", offset="int", stride="int", x="int", y="int", width="int", height="int")
    def setPixels(self, pixels, offset, stride, x, y, width, height):
        self.image.setRGB2(pixels, offset, height, x, y, width, height)
    

    def getWidth(self):
        return self.image.getWidth()
    

    def getHeight(self):
        return self.image.getHeight()
    

    def recycle(self):
        from ab.org.allbinary.DisposalUtil import DisposalUtil
        DisposalUtil.getInstance().disposeImage(self.image)
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.DisposalUtil import DisposalUtil
# from org.microemu.device.swt.SwtImmutableImage import SwtImmutableImage
# from org.microemu.device.swt.SwtMutableImage import SwtMutableImage


