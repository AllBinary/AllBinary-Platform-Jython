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

from ab.java.lang.JavaRuntimeStatic import java_divide


class AngleIncrementInfo(object):
    INCREMENT = "Inc: "

    def _init_fields(self):
        if "angleIncrement" not in vars(self): self.angleIncrement = 0
        if "DOWN_FRAME" not in vars(self): self.DOWN_FRAME = None
        if "UP_FRAME" not in vars(self): self.UP_FRAME = None
        if "LEFT_FRAME" not in vars(self): self.LEFT_FRAME = None
        if "RIGHT_FRAME" not in vars(self): self.RIGHT_FRAME = None
        self.frameUtil = FrameUtil.getInstance()
    

    def __init__(self, angleIncrement):
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        AngleIncrementInfo._init_fields(self)
        self.angleIncrement = angleIncrement
        angleFactory = AngleFactory.getInstance()
        smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
        self.DOWN_FRAME = smallIntegerSingletonFactory.getAt(java_divide(angleFactory.DOWN.getValue(), self.angleIncrement))
        self.UP_FRAME = smallIntegerSingletonFactory.getAt(int(angleFactory.UP.getValue()))
        self.LEFT_FRAME = smallIntegerSingletonFactory.getAt(java_divide(angleFactory.LEFT.getValue(), self.angleIncrement))
        self.RIGHT_FRAME = smallIntegerSingletonFactory.getAt(java_divide(angleFactory.RIGHT.getValue(), self.angleIncrement))
    

    def getFrameAngle(self, frame):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.frameUtil.getFrameAngle(frame, self.angleIncrement)
    

    def getAngleIncrement(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.angleIncrement
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return unicode(StringMaker().append(AngleIncrementInfo.INCREMENT).appendshort(self.angleIncrement))

    def __str__(self):
        return self.toString()
    

    def getClosestGeneralDirection(self, angle):
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.jsinterop.annotations.JsMethod import JsMethod
        closestDirection = SmallIntegerSingletonFactory.getInstance().getAt(360)
        if int(self.UP_FRAME) - angle < int(closestDirection) - angle:
            closestDirection = self.UP_FRAME
        if int(self.DOWN_FRAME) - angle < int(closestDirection) - angle:
            closestDirection = self.DOWN_FRAME
        if int(self.LEFT_FRAME) - angle < int(closestDirection) - angle:
            closestDirection = self.LEFT_FRAME
        if int(self.RIGHT_FRAME) - angle < int(closestDirection) - angle:
            closestDirection = self.RIGHT_FRAME
        return int(closestDirection)
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from jsinterop.annotations.JsProperty import JsProperty
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor
from ab.org.allbinary.math.FrameUtil import FrameUtil


