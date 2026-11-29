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
# package org.allbinary.animation.vector

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.color.ColorCompositeInterface import ColorCompositeInterface
from ab.org.allbinary.animation.vector.RectangleFilledAnimation import RectangleFilledAnimation


@java_inherited_overloads
class RectangleFilledAdjustedAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(RectangleFilledAnimation, ColorCompositeInterface))
    def _java_defaults(self):
        vars(self).setdefault("offsetX", 0)
        vars(self).setdefault("offsetY", 0)

    def _init_fields(self):
        if "offsetX" not in vars(self): self.offsetX = 0
        if "offsetY" not in vars(self): self.offsetY = 0
    

    def __init__(self, width, height, offsetX, offsetY, basicColor):
        RectangleFilledAdjustedAnimation._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(RectangleFilledAdjustedAnimation, self).__init__(width, height, basicColor)
        RectangleFilledAdjustedAnimation._init_fields(self)
        self.offsetX = offsetX
        self.offsetY = offsetY
        self.setBasicColorP(basicColor)
    

    def nextFrame(self):
        pass
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.basicSetColorUtil.setBasicColorP3(graphics, self.getBasicColorP(), self.getColor())
        java_super_call(super(RectangleFilledAdjustedAnimation, self), "paintXY", graphics, x + self.offsetX, y + self.offsetY)
    

    def setOffsetX(self, offsetX):
        self.offsetX = offsetX
    

    def setOffsetY(self, offsetY):
        self.offsetY = offsetY
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return java_super_call(super(RectangleFilledAdjustedAnimation, self), "getBasicColorP")
    

    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        java_super_call(super(RectangleFilledAdjustedAnimation, self), "setBasicColorP", basicColor)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColor import BasicColor


