# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.animation.vector

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.vector.RectangleFilledAnimation import RectangleFilledAnimation


@java_inherited_overloads
class ARectangleFilledAnimation(RectangleFilledAnimation):
    def _java_defaults(self):
        vars(self).setdefault("x", 0)
        vars(self).setdefault("y", 0)

    def _init_fields(self):
        if "x" not in vars(self): self.x = 0
        if "y" not in vars(self): self.y = 0
    

    def __init__(self):
        ARectangleFilledAnimation._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        super(ARectangleFilledAnimation, self).__init__(0, 0, BasicColorFactory.getInstance().BLACK)
        ARectangleFilledAnimation._init_fields(self)
    

    def nextFrame(self):
        pass
    

    @java_hints(graphics="Graphics", unusedX="int", unusedY="int")
    def paintXY(self, graphics, unusedX, unusedY):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(ARectangleFilledAnimation, self), "paintXY", graphics, self.x, self.y)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory


