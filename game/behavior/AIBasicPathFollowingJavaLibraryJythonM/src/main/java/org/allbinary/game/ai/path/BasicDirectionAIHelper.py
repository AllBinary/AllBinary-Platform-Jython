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
# package org.allbinary.game.ai.path

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import math
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class BasicDirectionAIHelper(object):

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "angleInfo" not in vars(self): self.angleInfo = None
    

    @java_hints(name="str", angleInfo="AngleInfo")
    def __init__(self, name, angleInfo):
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        BasicDirectionAIHelper._init_fields(self)
        self.name = name
        self.angleInfo = angleInfo
    

    @java_hints(frame="int")
    def turnAI(self, frame):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        keyDirection = -1
        directionAngle = self.angleInfo.getAngleIncrementInfo().getFrameAngle(frame)
        angle = self.angleInfo.getAngle()
        degrees = abs((_jw if [_jw for _jw in (directionAngle - angle,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        if degrees < 180:
            if angle > directionAngle:
                keyDirection = Canvas.LEFT
            elif angle < directionAngle:
                keyDirection = Canvas.RIGHT
        else:
            if angle > directionAngle:
                keyDirection = Canvas.RIGHT
            elif angle < directionAngle:
                keyDirection = Canvas.LEFT
        return keyDirection
    

    @java_hints(frame="int")
    def getAIKeyPressed(self, frame):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        angle = ((int(self.angleInfo.getAngleIncrementInfo().getFrameAngle(int(frame))) + 32768) % 65536 - 32768)
        if self.angleInfo.getAngle() != angle:
            return self.turnAI(int(frame))
        else:
            return Canvas.UP
    

    @java_hints(geographicMapDirectionData="Direction")
    def getAIKeyPressedFromDirection(self, geographicMapDirectionData):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.math.AngleIncrementInfo import AngleIncrementInfo
        keyDirection = -1
        angleIncrementInfo = self.angleInfo.getAngleIncrementInfo()
        directionFactory = DirectionFactory.getInstance()
        if geographicMapDirectionData is directionFactory.DOWN:
            keyDirection = self.getAIKeyPressed(angleIncrementInfo.DOWN_FRAME)
        elif geographicMapDirectionData is directionFactory.UP:
            keyDirection = self.getAIKeyPressed(angleIncrementInfo.UP_FRAME)
        elif geographicMapDirectionData is directionFactory.LEFT:
            keyDirection = self.getAIKeyPressed(angleIncrementInfo.LEFT_FRAME)
        elif geographicMapDirectionData is directionFactory.RIGHT:
            keyDirection = self.getAIKeyPressed(angleIncrementInfo.RIGHT_FRAME)
        return keyDirection
    

    def getAngleInfoP(self):
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        return self.angleInfo
    

    def getName(self):
        return self.name
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.direction.DirectionFactory import DirectionFactory
# from org.allbinary.math.AngleIncrementInfo import AngleIncrementInfo
# from org.allbinary.math.AngleInfo import AngleInfo


