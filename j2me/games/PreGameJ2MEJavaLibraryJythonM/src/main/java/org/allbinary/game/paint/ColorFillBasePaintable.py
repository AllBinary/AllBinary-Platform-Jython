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
# package org.allbinary.game.paint

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.color.ColorCompositeInterface import ColorCompositeInterface
from ab.org.allbinary.graphics.paint.Paintable import Paintable


@java_inherited_overloads
class ColorFillBasePaintable(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Paintable, ColorCompositeInterface))
    def _java_defaults(self):
        vars(self).setdefault("basicColor", None)
        vars(self).setdefault("colorP", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        self.basicColor = BasicColorFactory.getInstance().WHITE
        if "colorP" not in vars(self): self.colorP = 0
    

    @java_hints(basicColor="BasicColor")
    def __init__(self, basicColor):
        ColorFillBasePaintable._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(ColorFillBasePaintable, self).__init__()
        ColorFillBasePaintable._init_fields(self)
        self.setBasicColorP(basicColor)
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.basicColor = basicColor
        self.setColor(int(self.getBasicColorP()))
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.basicColor
    

    def getColor(self):
        return self.colorP
    

    @java_hints(color="int")
    def setColor(self, color):
        self.colorP = color
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory


