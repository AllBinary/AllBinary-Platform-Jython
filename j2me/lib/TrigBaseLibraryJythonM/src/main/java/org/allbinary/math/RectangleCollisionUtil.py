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
# package org.allbinary.math

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class RectangleCollisionUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return RectangleCollisionUtil.instance
    

    def __init__(self):
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        pass
    

    @java_hints(rectX1="int", rectY1="int", rectX2="int", rectY2="int", rect2X1="int", rect2Y1="int", rect2X2="int", rect2Y2="int")
    def isCollision(self, rectX1, rectY1, rectX2, rectY2, rect2X1, rect2Y1, rect2X2, rect2Y2):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if rect2X1 >= rectX2 or rect2Y1 >= rectY2 or rect2X2 <= rectX1 or rect2Y2 <= rectY1:
            return False
        else:
            return True
    

    @java_hints(rectX1="int", rectY1="int", rectX2="int", rectY2="int", x="int", y="int")
    def isInside(self, rectX1, rectY1, rectX2, rectY2, x, y):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if x >= rectX2 or y >= rectY2 or x <= rectX1 or y <= rectY1:
            return False
        else:
            return True
# from jsinterop.annotations.JsType import JsType
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor


def _RectangleCollisionUtil_instance():
    return RectangleCollisionUtil()

lazy_static(RectangleCollisionUtil, "instance", _RectangleCollisionUtil_instance)

