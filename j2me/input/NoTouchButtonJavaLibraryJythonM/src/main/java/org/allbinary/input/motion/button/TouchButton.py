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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.graphics.paint.Paintable import Paintable


@java_inherited_overloads
class TouchButton(Paintable):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("touchButtonInput", None)
        vars(self).setdefault("animationInterface", None)
        vars(self).setdefault("rawRectangle", None)
        vars(self).setdefault("xBorder", 0)
        vars(self).setdefault("yBorder", 0)
        vars(self).setdefault("rectangle", None)
        vars(self).setdefault("cellPosition", None)
        vars(self).setdefault("animationX", 0)
        vars(self).setdefault("animationY", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.RectangleFactory import RectangleFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "touchButtonInput" not in vars(self): self.touchButtonInput = None
        if "animationInterface" not in vars(self): self.animationInterface = None
        if "rawRectangle" not in vars(self): self.rawRectangle = None
        if "xBorder" not in vars(self): self.xBorder = 0
        if "yBorder" not in vars(self): self.yBorder = 0
        self.rectangle = RectangleFactory.SINGLETON
        if "cellPosition" not in vars(self): self.cellPosition = None
        if "animationX" not in vars(self): self.animationX = 0
        if "animationY" not in vars(self): self.animationY = 0
    

    @java_hints(touchButtonInput="TouchButtonInput", animationInterface="AnimationInterface", rawRectangle="Rectangle", cellPosition="CellPosition", xBorder="int", yBorder="int")
    def __init__(self, touchButtonInput, animationInterface, rawRectangle, cellPosition, xBorder, yBorder):
        TouchButton._java_defaults(self)
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.AnimationInterface import AnimationInterface
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        super(TouchButton, self).__init__()
        TouchButton._init_fields(self)
        self.touchButtonInput = touchButtonInput
        self.animationInterface = animationInterface
        self.rawRectangle = rawRectangle
        self.cellPosition = cellPosition
        self.xBorder = xBorder
        self.yBorder = yBorder
        self.updateRectangle()
        self.logUtil.putF(unicode(StringMaker().append("Created: ").append(unicode(self))), self, self.commonStrings.CONSTRUCTOR)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.animationInterface.paintXY(graphics, self.animationX, self.animationY)
    

    def updateRectangle(self):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        try:
            x = self.rawRectangle.getWidth() * self.cellPosition.getColumn()
            y = self.rawRectangle.getHeight() * self.cellPosition.getRow()
            pointFactory = PointFactory.getInstance()
            self.rectangle = Rectangle(pointFactory.createXY((_jw if [_jw for _jw in (x + self.xBorder,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y + self.yBorder,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)), self.rawRectangle.getWidth(), self.rawRectangle.getHeight())
            point = self.rectangle.getPoint()
            self.animationX = point.getX()
            self.animationY = point.getY()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "updateRectangle", e)
    

    def getCellPositionP(self):
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        return self.cellPosition
    

    def getRectangleP(self):
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        return self.rectangle
    

    def getTouchButtonInput(self):
        return self.touchButtonInput
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringBuffer = StringMaker()
        stringUtil = StringUtil.getInstance()
        stringBuffer.append("TouchButton: ")
        stringBuffer.append(stringUtil.toString(self.rectangle))
        stringBuffer.append(" CellPosition: ")
        stringBuffer.append(stringUtil.toString(self.cellPosition))
        stringBuffer.append(" xBorder: ")
        stringBuffer.appendint(self.xBorder)
        stringBuffer.append(" yBorder: ")
        stringBuffer.appendint(self.yBorder)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationInterface import AnimationInterface
# from org.allbinary.graphics.CellPosition import CellPosition
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.RectangleFactory import RectangleFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings


