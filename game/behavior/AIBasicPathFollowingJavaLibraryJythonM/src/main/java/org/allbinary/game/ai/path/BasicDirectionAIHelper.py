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

import math


class BasicDirectionAIHelper(object):

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "angleInfo" not in vars(self): self.angleInfo = None
    

    def __init__(self, name, angleInfo):
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        BasicDirectionAIHelper._init_fields(self)
        self.name = name
        self.angleInfo = angleInfo
    

    def turnAI(self, frame):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        keyDirection = -1
        directionAngle = self.angleInfo.getAngleIncrementInfo().getFrameAngle(frame)
        angle = self.angleInfo.getAngle()
        degrees = abs(directionAngle - angle)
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
    

    def getAIKeyPressed(self, frame):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        angle = ((int(self.angleInfo.getAngleIncrementInfo().getFrameAngle(int(frame))) + 32768) % 65536 - 32768)
        if self.angleInfo.getAngle() != angle:
            return self.turnAI(int(frame))
        else:
            return Canvas.UP
    

    def getAIKeyPressedFromDirection(self, geographicMapDirectionData):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.math.AngleIncrementInfo import AngleIncrementInfo
        keyDirection = -1
        angleIncrementInfo = self.angleInfo.getAngleIncrementInfo()
        directionFactory = DirectionFactory.getInstance()
        if geographicMapDirectionData == directionFactory.DOWN:
            keyDirection = self.getAIKeyPressed(angleIncrementInfo.DOWN_FRAME)
        elif geographicMapDirectionData == directionFactory.UP:
            keyDirection = self.getAIKeyPressed(angleIncrementInfo.UP_FRAME)
        elif geographicMapDirectionData == directionFactory.LEFT:
            keyDirection = self.getAIKeyPressed(angleIncrementInfo.LEFT_FRAME)
        elif geographicMapDirectionData == directionFactory.RIGHT:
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


