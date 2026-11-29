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
# package org.allbinary.animation.compound

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.animation.RotationAnimation import RotationAnimation


@java_inherited_overloads
class SimultaneousCompoundRotationAnimation(RotationAnimation):
    def _java_defaults(self):
        vars(self).setdefault("animationInterfaceArray", None)

    def _init_fields(self):
        if "animationInterfaceArray" not in vars(self): self.animationInterfaceArray = None
    

    def __init__(self, animationInterfaceArray, animationBehavior):
        SimultaneousCompoundRotationAnimation._java_defaults(self)
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        super(SimultaneousCompoundRotationAnimation, self).__init__(AngleInfo.getInstance(AngleFactory.getInstance().QUARTER_TOTAL_ANGLE), CircularIndexUtil.createInstance(4), animationBehavior)
        SimultaneousCompoundRotationAnimation._init_fields(self)
        self.animationInterfaceArray = animationInterfaceArray
    

    def setFrame(self, frameIndex):
        index = len(self.animationInterfaceArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            self.animationInterfaceArray[index].setFrame(frameIndex)
    

    def getFrame(self):
        return self.animationInterfaceArray[0].getFrame()
    

    # throws Exception
    def getAnimationSize(self):
        return self.animationInterfaceArray[0].getAnimationSize()
    

    def getSize(self):
        return self.animationInterfaceArray[0].getSize()
    

    def previousFrame(self):
        index = len(self.animationInterfaceArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            self.animationInterfaceArray[index].previousFrame()
    

    # throws Exception
    def nextFrame(self):
        index = len(self.animationInterfaceArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            self.animationInterfaceArray[index].nextFrame()
    

    def previousRotation(self):
        index = len(self.animationInterfaceArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            self.animationInterfaceArray[index].previousRotation()
    

    def nextRotation(self):
        index = len(self.animationInterfaceArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            self.animationInterfaceArray[index].nextRotation()
    

    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        index = len(self.animationInterfaceArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            self.animationInterfaceArray[index].paintXY(graphics, x, y)
    

    def paintThreedXYZ(self, graphics, x, y, z):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        index = len(self.animationInterfaceArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            self.animationInterfaceArray[index].paintThreedXYZ(graphics, x, y, z)
    

    def setFrameByDirection(self, direction):
        from ab.org.allbinary.direction.Direction import Direction
        index = len(self.animationInterfaceArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            self.animationInterfaceArray[index].setFrameByDirection(direction)
    

    def setFrameToAngle(self, angle):
        from ab.org.allbinary.math.Angle import Angle
        index = len(self.animationInterfaceArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            self.animationInterfaceArray[index].setFrameToAngle(angle)
    

    def adjustFrameToAngle(self, newAngle):
        from ab.org.allbinary.math.Angle import Angle
        self.adjustFrame(newAngle.getValue())
    

    def adjustFrame(self, angle):
        index = len(self.animationInterfaceArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            self.animationInterfaceArray[index].adjustFrame(angle)
    

    def getAngleInfoP(self):
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        return self.animationInterfaceArray[0].getAngleInfoP()
    

    def getAnimationInterfaceArray(self):
        return self.animationInterfaceArray
    

    def setAnimationInterfaceArray(self, animationInterfaceArray):
        self.animationInterfaceArray = animationInterfaceArray
    

    # throws Exception
    def set(self, gl):
        from ab.javax.microedition.khronos.opengles.GL import GL
        index = len(self.animationInterfaceArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            self.animationInterfaceArray[index].set(gl)
# from javax.microedition.khronos.opengles.GL import GL
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.math.Angle import Angle
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil


