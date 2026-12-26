# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.view

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase


@java_inherited_overloads
class ViewPosition(ViewPositionBase):
    def _java_defaults(self):
        vars(self).setdefault("allbinaryLayer", None)

    def _init_fields(self):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.allbinaryLayer = AllBinaryLayer.NULL_ALLBINARY_LAYER
    

    @staticmethod
    def getInstanceD():
        return ViewPosition(0, 0, 0)
    

    @java_hints(x="int", y="int", z="int")
    def __init__(self, x, y, z):
        ViewPosition._java_defaults(self)
        super(ViewPosition, self).__init__(x, y, z)
        ViewPosition._init_fields(self)
    

    def getX(self):
        return self.allbinaryLayer.getXP()
    

    def getY(self):
        return self.allbinaryLayer.getYP()
    

    def getZ(self):
        return self.allbinaryLayer.getZP()
    

    def getX2(self):
        return self.getX() + self.allbinaryLayer.getWidth()
    

    def getY2(self):
        return self.getY() + self.allbinaryLayer.getHeight()
    

    def getZ2(self):
        return int((self.getZ() + self.allbinaryLayer.getDepth()))
    

    @java_hints(allbinaryLayer="object")
    def setAllbinaryLayer(self, allbinaryLayer):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.allbinaryLayer = allbinaryLayer
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


