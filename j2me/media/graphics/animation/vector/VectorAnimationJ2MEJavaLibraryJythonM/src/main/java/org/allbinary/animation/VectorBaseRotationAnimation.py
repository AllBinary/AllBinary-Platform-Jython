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
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.RotationAnimation import RotationAnimation
from ab.org.allbinary.animation.VectorAnimationInterface import VectorAnimationInterface


@java_inherited_overloads
class VectorBaseRotationAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(RotationAnimation, VectorAnimationInterface))
    def _java_defaults(self):
        vars(self).setdefault("currentPoints", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.currentPoints = NullUtil.getInstance().NULL_INT_ARRAY_ARRAY_ARRAY
    

    def __init__(self, angleInfo, currentPoints, basicColor, animationBehavior):
        VectorBaseRotationAnimation._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        super(VectorBaseRotationAnimation, self).__init__(angleInfo, CircularIndexUtil.createInstance(java_divide(360, angleInfo.getAngleIncrementInfo().getAngleIncrement())), animationBehavior)
        VectorBaseRotationAnimation._init_fields(self)
        self.setPoints(currentPoints)
        self.setBasicColorP(basicColor)
    

    # throws Exception
    def getAnimationSize(self):
        return self.getSize()
    

    def getFrame(self):
        return self.circularIndexUtil.getIndex()
    

    def setFrame(self, index):
        self.circularIndexUtil.setIndex(index)
    

    def nextFrame(self):
        self.circularIndexUtil.next()
    

    def previousFrame(self):
        self.circularIndexUtil.previous()
    

    def getSize(self):
        return len(self.currentPoints)
    

    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.basicSetColorUtil.setBasicColorP(graphics, self.basicColor)
        try:
            nextPointX = 0
            nextPointY = 0
            nextPoint = None
            point = None
            currentPointsFrame = self.currentPoints[self.circularIndexUtil.getIndex()]
            size = len(currentPointsFrame)
            index = size - 2
            while True:
                index = index - 1
                if not (index >= 0): break
                nextPoint = currentPointsFrame[index]
                point = currentPointsFrame[index + 1]
                nextPointX = nextPoint[0]
                nextPointY = nextPoint[1]
                if nextPointX != 1000:
                    graphics.drawLine(point[0] + x, point[1] + y, nextPointX + x, nextPointY + y)
                else:
                    index -= 1
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "paintVectors", e)
    

    def getPoints(self, frame):
        return self.currentPoints[frame]
    

    def setPoints(self, currentPoints):
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        self.currentPoints = currentPoints
        self.circularIndexUtil = CircularIndexUtil.createInstance(len(self.currentPoints))
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return java_super_call(super(VectorBaseRotationAnimation, self), "getBasicColorP")
    

    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        java_super_call(super(VectorBaseRotationAnimation, self), "setBasicColorP", basicColor)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil


