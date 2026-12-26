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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.RotationAnimation import RotationAnimation


@java_inherited_overloads
class SimultaneousCompoundRotationAnimation(RotationAnimation):
    def _java_defaults(self):
        vars(self).setdefault("animationInterfaceArray", None)

    def _init_fields(self):
        if "animationInterfaceArray" not in vars(self): self.animationInterfaceArray = None
    

    @java_hints(animationInterfaceArray="list[RotationAnimation]", animationBehavior="AnimationBehavior")
    def __init__(self, animationInterfaceArray, animationBehavior):
        SimultaneousCompoundRotationAnimation._java_defaults(self)
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        super(SimultaneousCompoundRotationAnimation, self).__init__(AngleInfo.getInstance(AngleFactory.getInstance().QUARTER_TOTAL_ANGLE), CircularIndexUtil.createInstance(4), animationBehavior)
        SimultaneousCompoundRotationAnimation._init_fields(self)
        self.animationInterfaceArray = animationInterfaceArray
    

    @java_hints(frameIndex="int")
    def setFrame(self, frameIndex):
        index = len(self.animationInterfaceArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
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
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            self.animationInterfaceArray[index].previousFrame()
    

    # throws Exception
    def nextFrame(self):
        index = len(self.animationInterfaceArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            self.animationInterfaceArray[index].nextFrame()
    

    def previousRotation(self):
        index = len(self.animationInterfaceArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            self.animationInterfaceArray[index].previousRotation()
    

    def nextRotation(self):
        index = len(self.animationInterfaceArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            self.animationInterfaceArray[index].nextRotation()
    

    @java_hints(sequence="list[int]")
    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        index = len(self.animationInterfaceArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            self.animationInterfaceArray[index].paintXY(graphics, x, y)
    

    @java_hints(graphics="Graphics", x="int", y="int", z="int")
    def paintThreedXYZ(self, graphics, x, y, z):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        index = len(self.animationInterfaceArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            self.animationInterfaceArray[index].paintThreedXYZ(graphics, x, y, z)
    

    @java_hints(direction="Direction")
    def setFrameByDirection(self, direction):
        from ab.org.allbinary.direction.Direction import Direction
        index = len(self.animationInterfaceArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            self.animationInterfaceArray[index].setFrameByDirection(direction)
    

    @java_hints(angle="Angle")
    def setFrameToAngle(self, angle):
        from ab.org.allbinary.math.Angle import Angle
        index = len(self.animationInterfaceArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            self.animationInterfaceArray[index].setFrameToAngle(angle)
    

    @java_hints(newAngle="Angle")
    def adjustFrameToAngle(self, newAngle):
        from ab.org.allbinary.math.Angle import Angle
        self.adjustFrame(newAngle.getValue())
    

    @java_hints(angle="int")
    def adjustFrame(self, angle):
        index = len(self.animationInterfaceArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            self.animationInterfaceArray[index].adjustFrame(angle)
    

    def getAngleInfoP(self):
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        return self.animationInterfaceArray[0].getAngleInfoP()
    

    def getAnimationInterfaceArray(self):
        return self.animationInterfaceArray
    

    @java_hints(animationInterfaceArray="list[RotationAnimation]")
    def setAnimationInterfaceArray(self, animationInterfaceArray):
        self.animationInterfaceArray = animationInterfaceArray
    

    # throws Exception
    @java_hints(gl="GL")
    def set(self, gl):
        from ab.javax.microedition.khronos.opengles.GL import GL
        index = len(self.animationInterfaceArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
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


