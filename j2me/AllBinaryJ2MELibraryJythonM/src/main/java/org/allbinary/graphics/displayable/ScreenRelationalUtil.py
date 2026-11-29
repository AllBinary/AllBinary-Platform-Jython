# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.displayable

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ScreenRelationalUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ScreenRelationalUtil.instance
    

    def getScaleImage(self, image):
        from ab.javax.microedition.lcdui.Image import Image
        return self.getScaleWH(image.getWidth(), image.getHeight())
    

    def getScaleWH(self, aWidth, aHeight):
        return self.getScaleWHA(aWidth, aHeight, 20)
    

    def getScaleWHA(self, aWidth, aHeight, add):
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        displayInfoSingleton = DisplayInfoSingleton.getInstance()
        last = displayInfoSingleton.getLast()
        width = float(last[displayInfoSingleton.WIDTH])
        height = float(last[displayInfoSingleton.HEIGHT])
        largestSize = width
        if largestSize < height:
            largestSize = height
        scale = (largestSize) / float(aWidth)
        return scale
    

    def getScaledHeight(self, aWidth, aHeight):
        return int((self.getScaleWH(aWidth, aHeight) * float(aHeight)))
    

    def getScaledHeightAdd(self, aWidth, aHeight, add):
        return int((self.getScaleWHA(aWidth, aHeight, add) * float(aHeight)))
# from javax.microedition.lcdui.Image import Image


def _ScreenRelationalUtil_instance():
    return ScreenRelationalUtil()

lazy_static(ScreenRelationalUtil, "instance", _ScreenRelationalUtil_instance)

