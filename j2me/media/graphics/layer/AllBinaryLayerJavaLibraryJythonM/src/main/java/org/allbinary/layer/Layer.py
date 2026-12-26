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
# package org.allbinary.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class Layer(object):
    ID = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "x" not in vars(self): self.x = 0
        if "y" not in vars(self): self.y = 0
        self.z = 3
        if "width" not in vars(self): self.width = 0
        if "height" not in vars(self): self.height = 0
        self.visible = True
    

    @java_hints(width="int", height="int")
    def __init__(self, width, height):
        Layer._init_fields(self)
        self.setLayerWidth(width)
        self.setLayerHeight(height)
    

    @java_hints(x="int", y="int", z="int")
    def setPosition(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    

    @java_hints(dx="int", dy="int")
    def moveDXY(self, dx, dy):
        self.x = (_jw if [_jw for _jw in (self.x + dx,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.y = (_jw if [_jw for _jw in (self.y + dy,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    @java_hints(dx="int", dy="int", dz="int")
    def moveDXYZ(self, dx, dy, dz):
        self.x = (_jw if [_jw for _jw in (self.x + dx,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.y = (_jw if [_jw for _jw in (self.y + dy,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.z = (_jw if [_jw for _jw in (self.z + dz,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    def getXP(self):
        return self.x
    

    def getYP(self):
        return self.y
    

    def getZP(self):
        return self.z
    

    def getWidth(self):
        return self.width
    

    def getHeight(self):
        return self.height
    

    def getDepth(self):
        return 0
    

    @java_hints(visible="bool")
    def setVisible(self, visible):
        self.visible = visible
    

    def isVisible(self):
        return self.visible
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        canvasStrings = CanvasStrings.getInstance()
        self.logUtil.putF(commonStrings.NOT_IMPLEMENTED, self, canvasStrings.PAINT)
    

    @java_hints(width="int")
    def setLayerWidth(self, width):
        if width < 0:
            raise ValueError()
        self.width = width
    

    @java_hints(height="int")
    def setLayerHeight(self, height):
        if height < 0:
            raise ValueError()
        self.height = height
    

    @java_hints(stringBuffer="StringMaker")
    def toStringAppend(self, stringBuffer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        pass
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings


def _Layer_ID():
    from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
    return SmallIntegerSingletonFactory.getInstance().getAt(0)

lazy_static(Layer, "ID", _Layer_ID)

