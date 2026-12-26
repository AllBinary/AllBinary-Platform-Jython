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
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.RotationAnimation import RotationAnimation
from ab.org.allbinary.animation.compound.CompoundAnimationInterface import CompoundAnimationInterface


@java_inherited_overloads
class AutoCompoundRotationAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(RotationAnimation, CompoundAnimationInterface))
    def _java_defaults(self):
        vars(self).setdefault("animationInterfaceArray", None)

    def _init_fields(self):
        if "animationInterfaceArray" not in vars(self): self.animationInterfaceArray = None
    

    @java_hints(animationInterfaceArray="list[RotationAnimation]", animationBehavior="AnimationBehavior")
    def __init__(self, animationInterfaceArray, animationBehavior):
        AutoCompoundRotationAnimation._java_defaults(self)
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        super(AutoCompoundRotationAnimation, self).__init__(AngleInfo.getInstance(AngleFactory.getInstance().QUARTER_TOTAL_ANGLE), CircularIndexUtil.createInstance(4), animationBehavior)
        AutoCompoundRotationAnimation._init_fields(self)
        self.animationInterfaceArray = animationInterfaceArray
        self.circularIndexUtil = CircularIndexUtil.createInstance(len(self.animationInterfaceArray))
    

    @java_hints(index="int")
    def setFrame(self, index):
        self.animationInterfaceArray[self.circularIndexUtil.getIndex()].setFrame(index)
    

    def getFrame(self):
        return self.animationInterfaceArray[self.circularIndexUtil.getIndex()].getFrame()
    

    # throws Exception
    def getAnimationSize(self):
        return self.animationInterfaceArray[self.circularIndexUtil.getIndex()].getAnimationSize()
    

    def getSize(self):
        return self.animationInterfaceArray[self.circularIndexUtil.getIndex()].getSize()
    

    def previousFrame(self):
        self.circularIndexUtil.previous()
        self.animationInterfaceArray[self.circularIndexUtil.getIndex()].previousFrame()
    

    # throws Exception
    def nextFrame(self):
        self.circularIndexUtil.next()
        self.animationInterfaceArray[self.circularIndexUtil.getIndex()].nextFrame()
    

    def previousRotation(self):
        self.animationInterfaceArray[self.circularIndexUtil.getIndex()].previousRotation()
    

    def nextRotation(self):
        self.animationInterfaceArray[self.circularIndexUtil.getIndex()].nextRotation()
    

    @java_hints(sequence="list[int]")
    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.animationInterfaceArray[self.circularIndexUtil.getIndex()].paintXY(graphics, x, y)
    

    @java_hints(graphics="Graphics", x="int", y="int", z="int")
    def paintThreedXYZ(self, graphics, x, y, z):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.animationInterfaceArray[self.circularIndexUtil.getIndex()].paintThreedXYZ(graphics, x, y, z)
    

    def getCurrentAnimation(self):
        from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
        return self.animationInterfaceArray[self.circularIndexUtil.getIndex()]
    

    def nextAnimation(self):
        frame = self.getFrame()
        self.circularIndexUtil.next()
        self.setFrame(frame)
    

    def previousAnimation(self):
        frame = self.getFrame()
        self.circularIndexUtil.previous()
        self.setFrame(frame)
    

    @java_hints(index="int")
    def setAnimation(self, index):
        frame = self.getFrame()
        self.circularIndexUtil.setIndex(index)
        self.setFrame(frame)
    

    @java_hints(direction="Direction")
    def setFrameByDirection(self, direction):
        from ab.org.allbinary.direction.Direction import Direction
        self.animationInterfaceArray[self.circularIndexUtil.getIndex()].setFrameByDirection(direction)
    

    @java_hints(angle="Angle")
    def setFrameToAngle(self, angle):
        from ab.org.allbinary.math.Angle import Angle
        self.animationInterfaceArray[self.circularIndexUtil.getIndex()].setFrameToAngle(angle)
    

    @java_hints(newAngle="Angle")
    def adjustFrameToAngle(self, newAngle):
        from ab.org.allbinary.math.Angle import Angle
        self.adjustFrame(newAngle.getValue())
    

    @java_hints(angle="int")
    def adjustFrame(self, angle):
        self.animationInterfaceArray[self.circularIndexUtil.getIndex()].adjustFrame(angle)
    

    def getAngleInfoP(self):
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        return self.animationInterfaceArray[self.circularIndexUtil.getIndex()].getAngleInfoP()
    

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
# from org.allbinary.animation.IndexedAnimation import IndexedAnimation
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.math.Angle import Angle
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil


