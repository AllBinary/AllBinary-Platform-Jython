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
# package org.allbinary.graphics

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.GPoint import GPoint


@java_inherited_overloads
class CustomGPoint(GPoint):
    NULL_CUSTOM_POINT = None
    def _java_defaults(self):
        vars(self).setdefault("cx", 0)
        vars(self).setdefault("cy", 0)
        vars(self).setdefault("cz", 0)

    def _init_fields(self):
        if "cx" not in vars(self): self.cx = 0
        if "cy" not in vars(self): self.cy = 0
        if "cz" not in vars(self): self.cz = 0
    

    @staticmethod
    @java_hints(point="GPoint")
    def getInstance(point):
        return CustomGPoint(point.getX(), point.getY(), point.getZ())
    

    @staticmethod
    @java_hints(x="int", y="int")
    def getInstance3(x, y):
        return CustomGPoint(x, y, 3)
    

    @java_hints(x="int", y="int", z="int")
    def __init__(self, x, y, z):
        CustomGPoint._java_defaults(self)
        super(CustomGPoint, self).__init__(x, y, z)
        CustomGPoint._init_fields(self)
    

    @java_hints(x="int")
    def setX(self, x):
        self.cx = x
    

    def getX(self):
        return self.cx
    

    @java_hints(y="int")
    def setY(self, y):
        self.cy = y
    

    def getY(self):
        return self.cy
    

    @java_hints(z="int")
    def setZ(self, z):
        self.cz = z
    

    def getZ(self):
        return self.cz


def _CustomGPoint_NULL_CUSTOM_POINT():
    return CustomGPoint(0, 0, 0)

lazy_static(CustomGPoint, "NULL_CUSTOM_POINT", _CustomGPoint_NULL_CUSTOM_POINT)

