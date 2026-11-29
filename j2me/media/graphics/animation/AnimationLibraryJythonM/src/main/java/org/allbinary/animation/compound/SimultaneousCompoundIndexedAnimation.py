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
from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation


@java_inherited_overloads
class SimultaneousCompoundIndexedAnimation(IndexedAnimation):
    def _java_defaults(self):
        vars(self).setdefault("animationInterfaceArray", None)

    def _init_fields(self):
        if "animationInterfaceArray" not in vars(self): self.animationInterfaceArray = None
    

    def __init__(self, animationInterfaceArray, animationBehavior):
        SimultaneousCompoundIndexedAnimation._java_defaults(self)
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        super(SimultaneousCompoundIndexedAnimation, self).__init__(animationBehavior)
        SimultaneousCompoundIndexedAnimation._init_fields(self)
        self.animationInterfaceArray = animationInterfaceArray
    

    def setFrame(self, frameIndex):
        indexedAnimation = None
        index = len(self.animationInterfaceArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            indexedAnimation = self.animationInterfaceArray[index]
            indexedAnimation.setFrame(frameIndex)
    

    def getFrame(self):
        indexedAnimation = self.animationInterfaceArray[0]
        return indexedAnimation.getFrame()
    

    def getSize(self):
        indexedAnimation = self.animationInterfaceArray[0]
        return indexedAnimation.getSize()
    

    def previousFrame(self):
        indexedAnimation = None
        index = len(self.animationInterfaceArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            indexedAnimation = self.animationInterfaceArray[index]
            indexedAnimation.previousFrame()
    

    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
    

    # throws Exception
    def nextFrame(self):
        index = len(self.animationInterfaceArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            self.animationInterfaceArray[index].nextFrame()
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        size = len(self.animationInterfaceArray)
        for index in range(0, size):
            self.animationInterfaceArray[index].paintXY(graphics, x, y)
    

    def paintThreedXYZ(self, graphics, x, y, z):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        size = len(self.animationInterfaceArray)
        for index in range(0, size):
            self.animationInterfaceArray[index].paintThreedXYZ(graphics, x, y, z)
    

    def getAnimationInterfaceArray(self):
        from ab.org.allbinary.animation.Animation import Animation
        return self.animationInterfaceArray
    

    def setAnimationInterfaceArray(self, animationInterfaceArray):
        from ab.org.allbinary.animation.Animation import Animation
        self.animationInterfaceArray = animationInterfaceArray
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil


