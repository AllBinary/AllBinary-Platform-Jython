# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.displayable

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ScreenRelationalUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ScreenRelationalUtil.instance
    

    @java_hints(image="Image")
    def getScaleImage(self, image):
        from ab.javax.microedition.lcdui.Image import Image
        return self.getScaleWH(image.getWidth(), image.getHeight())
    

    @java_hints(aWidth="int", aHeight="int")
    def getScaleWH(self, aWidth, aHeight):
        return self.getScaleWHA(aWidth, aHeight, 20)
    

    @java_hints(aWidth="int", aHeight="int", add="int")
    def getScaleWHA(self, aWidth, aHeight, add):
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        displayInfoSingleton = DisplayInfoSingleton.getInstance()
        last = displayInfoSingleton.getLast()
        width = float(last[displayInfoSingleton.WIDTH])
        height = float(last[displayInfoSingleton.HEIGHT])
        largestSize = width
        if largestSize < height:
            largestSize = height
        scale = ((largestSize) / float(aWidth) if float(aWidth) else java_fdiv((largestSize), float(aWidth)))
        return scale
    

    @java_hints(aWidth="int", aHeight="int")
    def getScaledHeight(self, aWidth, aHeight):
        return java_d2i((self.getScaleWH(aWidth, aHeight) * float(aHeight)))
    

    @java_hints(aWidth="int", aHeight="int", add="int")
    def getScaledHeightAdd(self, aWidth, aHeight, add):
        return java_d2i((self.getScaleWHA(aWidth, aHeight, add) * float(aHeight)))
# from javax.microedition.lcdui.Image import Image


def _ScreenRelationalUtil_instance():
    return ScreenRelationalUtil()

lazy_static(ScreenRelationalUtil, "instance", _ScreenRelationalUtil_instance)

