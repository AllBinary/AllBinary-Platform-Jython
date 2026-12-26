# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.LinePathAnimation import LinePathAnimation


@java_inherited_overloads
class LinePathRelativeAnimation(LinePathAnimation):
    instanceC = None

    def __init__(self):
        super(LinePathRelativeAnimation, self).__init__()
    

    @staticmethod
    def getInstance():
        return LinePathRelativeAnimation.instanceC
    

    @java_hints(graphics="Graphics", point="GPoint", nextPoint="GPoint", tiledLayer="Layer")
    def paint(self, graphics, point, nextPoint, tiledLayer):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.layer.Layer import Layer
        graphics.drawLine(nextPoint.getX() - tiledLayer.getXP(), nextPoint.getY() - tiledLayer.getYP(), point.getX() - tiledLayer.getXP(), point.getY() - tiledLayer.getYP())
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.layer.Layer import Layer


def _LinePathRelativeAnimation_instanceC():
    return LinePathRelativeAnimation()

lazy_static(LinePathRelativeAnimation, "instanceC", _LinePathRelativeAnimation_instanceC)

