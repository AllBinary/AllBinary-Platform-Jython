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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.Animation import Animation
from ab.org.allbinary.graphics.color.ColorCompositeInterface import ColorCompositeInterface
from ab.org.allbinary.layer.PositionInterface import PositionInterface


@java_inherited_overloads
class LineAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Animation, ColorCompositeInterface, PositionInterface))
    def _java_defaults(self):
        vars(self).setdefault("newLine", None)
        vars(self).setdefault("tempLine", None)
        vars(self).setdefault("line", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.newLine = [[0] * (2) for _ in range(2)]
        self.tempLine = NullUtil.getInstance().NULL_INT_ARRAY_ARRAY
        self.line = [[0] * (2) for _ in range(2)]
    

    @java_hints(basicColor="BasicColor")
    def __init__(self, basicColor):
        LineAnimation._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(LineAnimation, self).__init__()
        LineAnimation._init_fields(self)
        self.setBasicColorP(basicColor)
    

    @java_hints(x="int", y="int")
    def init(self, x, y):
        self.newLine[0][0] = x
        self.newLine[0][1] = y
        self.newLine[1][0] = x
        self.newLine[1][1] = y
        self.tempLine = self.line
        self.line = self.newLine
        self.newLine = self.tempLine
    

    @java_hints(x="int", y="int", z="int")
    def setPosition(self, x, y, z):
        self.newLine[0][0] = self.line[1][0]
        self.newLine[0][1] = self.line[1][1]
        self.newLine[1][0] = x
        self.newLine[1][1] = y
        self.tempLine = self.line
        self.line = self.newLine
        self.newLine = self.tempLine
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        currentLine = self.line
        self.basicSetColorUtil.setBasicColorP3(graphics, self.getBasicColorP(), self.getColor())
        graphics.drawLine(currentLine[0][0], currentLine[0][1], currentLine[1][0], currentLine[1][1])
    

    def nextFrame(self):
        pass
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return java_super_call(super(LineAnimation, self), "getBasicColorP")
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        java_super_call(super(LineAnimation, self), "setBasicColorP", basicColor)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.logic.NullUtil import NullUtil


