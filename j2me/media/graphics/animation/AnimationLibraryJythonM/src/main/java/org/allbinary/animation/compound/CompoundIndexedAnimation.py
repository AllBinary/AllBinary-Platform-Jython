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
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
from ab.org.allbinary.animation.compound.CompoundAnimationInterface import CompoundAnimationInterface


@java_inherited_overloads
class CompoundIndexedAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(IndexedAnimation, CompoundAnimationInterface))
    def _java_defaults(self):
        vars(self).setdefault("circularIndexUtil", None)
        vars(self).setdefault("animationInterfaceArray", None)

    def _init_fields(self):
        if "circularIndexUtil" not in vars(self): self.circularIndexUtil = None
        if "animationInterfaceArray" not in vars(self): self.animationInterfaceArray = None
    

    def __init__(self, animationInterfaceArray, animationBehavior):
        CompoundIndexedAnimation._java_defaults(self)
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        super(CompoundIndexedAnimation, self).__init__(animationBehavior)
        CompoundIndexedAnimation._init_fields(self)
        self.animationInterfaceArray = animationInterfaceArray
        self.circularIndexUtil = CircularIndexUtil.createInstance(len(self.animationInterfaceArray))
    

    def setFrame(self, index):
        indexedAnimation = self.animationInterfaceArray[self.circularIndexUtil.getIndex()]
        indexedAnimation.setFrame(index)
    

    def getFrame(self):
        indexedAnimation = self.animationInterfaceArray[self.circularIndexUtil.getIndex()]
        return indexedAnimation.getFrame()
    

    def getSize(self):
        indexedAnimation = self.animationInterfaceArray[self.circularIndexUtil.getIndex()]
        return indexedAnimation.getSize()
    

    def previousFrame(self):
        indexedAnimation = self.animationInterfaceArray[self.circularIndexUtil.getIndex()]
        indexedAnimation.previousFrame()
    

    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
    

    # throws Exception
    def nextFrame(self):
        self.animationInterfaceArray[self.circularIndexUtil.getIndex()].nextFrame()
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.animationInterfaceArray[self.circularIndexUtil.getIndex()].paintXY(graphics, x, y)
    

    def paintThreedXYZ(self, graphics, x, y, z):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.animationInterfaceArray[self.circularIndexUtil.getIndex()].paintThreedXYZ(graphics, x, y, z)
    

    def getCurrentAnimation(self):
        return self.animationInterfaceArray[self.circularIndexUtil.getIndex()]
    

    def nextAnimation(self):
        frame = self.getFrame()
        self.circularIndexUtil.next()
        self.setFrame(frame)
    

    def previousAnimation(self):
        frame = self.getFrame()
        self.circularIndexUtil.previous()
        self.setFrame(frame)
    

    def setAnimation(self, index):
        frame = self.getFrame()
        self.circularIndexUtil.setIndex(index)
        self.setFrame(frame)
    

    def getAnimationInterfaceArray(self):
        from ab.org.allbinary.animation.Animation import Animation
        return self.animationInterfaceArray
    

    def setAnimationInterfaceArray(self, animationInterfaceArray):
        from ab.org.allbinary.animation.Animation import Animation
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
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil


