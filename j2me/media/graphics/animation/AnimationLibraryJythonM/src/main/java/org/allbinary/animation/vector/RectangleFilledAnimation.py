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
class RectangleFilledAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Animation, ColorCompositeInterface))
    def _java_defaults(self):
        vars(self).setdefault("widthP", 0)
        vars(self).setdefault("heightP", 0)

    def _init_fields(self):
        if "widthP" not in vars(self): self.widthP = 0
        if "heightP" not in vars(self): self.heightP = 0
    

    def __init__(self, width, height, basicColor):
        RectangleFilledAnimation._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(RectangleFilledAnimation, self).__init__()
        RectangleFilledAnimation._init_fields(self)
        self.widthP = width
        self.heightP = height
        self.setBasicColorP(basicColor)
    

    def nextFrame(self):
        pass
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.basicSetColorUtil.setBasicColorP3(graphics, self.getBasicColorP(), self.getColor())
        graphics.fillRect(x, y, self.widthP, self.heightP)
    

    def setWidth(self, width):
        self.widthP = width
    

    def setHeight(self, height):
        self.heightP = height
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return java_super_call(super(RectangleFilledAnimation, self), "getBasicColorP")
    

    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        java_super_call(super(RectangleFilledAnimation, self), "setBasicColorP", basicColor)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColor import BasicColor


