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
    

    def __init__(self, width, height):
        Layer._init_fields(self)
        self.setLayerWidth(width)
        self.setLayerHeight(height)
    

    def setPosition(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    

    def moveDXY(self, dx, dy):
        self.x += dx
        self.y += dy
    

    def moveDXYZ(self, dx, dy, dz):
        self.x += dx
        self.y += dy
        self.z += dz
    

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
    

    def setVisible(self, visible):
        self.visible = visible
    

    def isVisible(self):
        return self.visible
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        canvasStrings = CanvasStrings.getInstance()
        self.logUtil.putF(commonStrings.NOT_IMPLEMENTED, self, canvasStrings.PAINT)
    

    def setLayerWidth(self, width):
        if width < 0:
            raise ValueError()
        self.width = width
    

    def setLayerHeight(self, height):
        if height < 0:
            raise ValueError()
        self.height = height
    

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

