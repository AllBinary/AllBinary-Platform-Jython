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
from ab.org.allbinary.animation.Animation import Animation
from ab.org.allbinary.graphics.color.ColorCompositeInterface import ColorCompositeInterface


@java_inherited_overloads
class RectangleAdjustedAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Animation, ColorCompositeInterface))
    def _java_defaults(self):
        vars(self).setdefault("width", 0)
        vars(self).setdefault("height", 0)
        vars(self).setdefault("offsetX", 0)
        vars(self).setdefault("offsetY", 0)

    def _init_fields(self):
        if "width" not in vars(self): self.width = 0
        if "height" not in vars(self): self.height = 0
        if "offsetX" not in vars(self): self.offsetX = 0
        if "offsetY" not in vars(self): self.offsetY = 0
    

    def __init__(self, width, height, offsetX, offsetY, basicColor):
        RectangleAdjustedAnimation._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(RectangleAdjustedAnimation, self).__init__()
        RectangleAdjustedAnimation._init_fields(self)
        self.width = width
        self.height = height
        self.offsetX = offsetX
        self.offsetY = offsetY
        self.setBasicColorP(basicColor)
    

    def nextFrame(self):
        pass
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.basicSetColorUtil.setBasicColorP3(graphics, self.getBasicColorP(), self.getColor())
        graphics.drawRect(x + self.offsetX, y + self.offsetY, self.width, self.height)
    

    def setWidth(self, width):
        self.width = width
    

    def setHeight(self, height):
        self.height = height
    

    def setOffsetX(self, offsetX):
        self.offsetX = offsetX
    

    def setOffsetY(self, offsetY):
        self.offsetY = offsetY
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return java_super_call(super(RectangleAdjustedAnimation, self), "getBasicColorP")
    

    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        java_super_call(super(RectangleAdjustedAnimation, self), "setBasicColorP", basicColor)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColor import BasicColor


