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
# package org.allbinary.game.graphics.hud

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class HudGraphicsPosition(object):
    NULL_HUD_GRAPHICS_POSITION = None

    def _init_fields(self):
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        if "anchor" not in vars(self): self.anchor = 0
        self.point = PointFactory.getInstance().ZERO_ZERO
    

    @java_hints(point="GPoint", anchor="int")
    def __init__(self, point, anchor):
        from ab.org.allbinary.graphics.GPoint import GPoint
        HudGraphicsPosition._init_fields(self)
        self.setAnchor(anchor)
        self.setPoint(point)
    

    def getAnchor(self):
        return self.anchor
    

    @java_hints(anchor="int")
    def setAnchor(self, anchor):
        self.anchor = anchor
    

    def getPoint(self):
        from ab.org.allbinary.graphics.GPoint import GPoint
        return self.point
    

    @java_hints(point="GPoint")
    def setPoint(self, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        self.point = point
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory


def _HudGraphicsPosition_NULL_HUD_GRAPHICS_POSITION():
    from ab.org.allbinary.graphics.PointFactory import PointFactory
    return HudGraphicsPosition(PointFactory.getInstance().ZERO_ZERO, 9)

lazy_static(HudGraphicsPosition, "NULL_HUD_GRAPHICS_POSITION", _HudGraphicsPosition_NULL_HUD_GRAPHICS_POSITION)

