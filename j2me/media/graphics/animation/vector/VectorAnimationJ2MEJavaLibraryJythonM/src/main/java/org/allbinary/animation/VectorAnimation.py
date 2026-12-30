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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
from ab.org.allbinary.animation.VectorAnimationInterface import VectorAnimationInterface


@java_inherited_overloads
class VectorAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(IndexedAnimation, VectorAnimationInterface))
    def _java_defaults(self):
        vars(self).setdefault("currentPoints", None)
        vars(self).setdefault("circularIndexUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        self.currentPoints = NullUtil.getInstance().NULL_INT_ARRAY_ARRAY_ARRAY
        self.circularIndexUtil = CircularIndexUtil.createInstance(0)
    

    @staticmethod
    @java_hints(currentPoints2="list[list[int]]", basicColor="BasicColor", animationBehavior="AnimationBehavior")
    def createVectorAnimation(currentPoints2, basicColor, animationBehavior):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        currentPoints = [[[0] * (2) for _ in range(len(currentPoints2))] for _ in range(1)]
        size = len(currentPoints2)
        for index in range(0, size):
            currentPoints[0][index][0] = currentPoints2[index][0]
            currentPoints[0][index][1] = currentPoints2[index][1]
        return VectorAnimation(currentPoints, basicColor, animationBehavior)
    

    @java_hints(currentPoints="list[list[list[int]]]", basicColor="BasicColor", animationBehavior="AnimationBehavior")
    def __init__(self, currentPoints, basicColor, animationBehavior):
        VectorAnimation._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(VectorAnimation, self).__init__(animationBehavior)
        VectorAnimation._init_fields(self)
        self.setPoints(currentPoints)
        self.setBasicColorP(basicColor)
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        changed = False
        if self.getBasicColorP() is None or int(self.getBasicColorP()) != int(basicColor):
            changed = True
        java_super_call(super(VectorAnimation, self), "setBasicColorP", basicColor)
        if changed:
            self.updateModifiers()
    

    @java_hints(basicColor="BasicColor")
    def changeBasicColor(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        changed = False
        if self.getChangeBasicColor() is None or int(self.getChangeBasicColor()) != int(basicColor):
            changed = True
        java_super_call(super(VectorAnimation, self), "changeBasicColor", basicColor)
        if changed:
            self.updateModifiers()
    

    @java_hints(alpha="int")
    def setAlpha(self, alpha):
        changed = False
        if self.alphaP != alpha:
            changed = True
        java_super_call(super(VectorAnimation, self), "setAlpha", alpha)
        if changed:
            self.updateModifiers()
    

    @java_hints(scaleX="float", scaleY="float")
    def setScale(self, scaleX, scaleY):
        pass
    

    @java_hints(maxScaleX="float", maxScaleY="float")
    def setMaxScale(self, maxScaleX, maxScaleY):
        pass
    

    def updateModifiers(self):
        pass
    

    # throws Exception
    def getAnimationSize(self):
        return self.getSize()
    

    def getSize(self):
        return len(self.currentPoints)
    

    @java_hints(sequence="list[int]")
    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
    

    def nextFrame(self):
        self.circularIndexUtil.next()
    

    def previousFrame(self):
        self.circularIndexUtil.previous()
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintVectors(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        try:
            nextPointX = 0
            nextPointY = 0
            nextPoint = None
            point = None
            currentPointsFrame = self.currentPoints[self.circularIndexUtil.getIndex()]
            size = len(currentPointsFrame)
            index = (_jw if [_jw for _jw in (size - 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
                nextPoint = currentPointsFrame[index]
                point = currentPointsFrame[index + 1]
                nextPointX = nextPoint[0]
                nextPointY = nextPoint[1]
                if nextPointX != 1000:
                    graphics.drawLine((_jw if [_jw for _jw in (point[0] + x,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (point[1] + y,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (nextPointX + x,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (nextPointY + y,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                else:
                    index = index - 1 if index != -2147483648 else 2147483647
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "paintVectors", e)
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.basicSetColorUtil.setBasicColorP(graphics, self.basicColor)
        self.paintVectors(graphics, x, y)
    

    def getFrame(self):
        return self.circularIndexUtil.getIndex()
    

    @java_hints(index="int")
    def setFrame(self, index):
        self.circularIndexUtil.setIndex(index)
    

    @java_hints(frame="int")
    def getPoints(self, frame):
        return self.currentPoints[frame]
    

    @java_hints(currentPoints="list[list[list[int]]]")
    def setPoints(self, currentPoints):
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        self.currentPoints = currentPoints
        self.circularIndexUtil = CircularIndexUtil.createInstance(len(currentPoints))
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return java_super_call(super(VectorAnimation, self), "getBasicColorP")
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil


