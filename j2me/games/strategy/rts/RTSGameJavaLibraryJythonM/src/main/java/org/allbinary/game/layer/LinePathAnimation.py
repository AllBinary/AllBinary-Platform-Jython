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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LinePathAnimation(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return LinePathAnimation.instance
    

    @java_hints(graphics="Graphics", point="GPoint", nextPoint="GPoint", tiledLayer="Layer")
    def paint(self, graphics, point, nextPoint, tiledLayer):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.layer.Layer import Layer
        graphics.drawLine(nextPoint.getX(), nextPoint.getY(), point.getX(), point.getY())
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.layer.Layer import Layer


def _LinePathAnimation_instance():
    return LinePathAnimation()

lazy_static(LinePathAnimation, "instance", _LinePathAnimation_instance)

