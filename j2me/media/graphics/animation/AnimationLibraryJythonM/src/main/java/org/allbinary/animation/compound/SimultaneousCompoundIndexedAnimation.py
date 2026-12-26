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
from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation


@java_inherited_overloads
class SimultaneousCompoundIndexedAnimation(IndexedAnimation):
    def _java_defaults(self):
        vars(self).setdefault("animationInterfaceArray", None)

    def _init_fields(self):
        if "animationInterfaceArray" not in vars(self): self.animationInterfaceArray = None
    

    @java_hints(animationInterfaceArray="list[Animation]", animationBehavior="AnimationBehavior")
    def __init__(self, animationInterfaceArray, animationBehavior):
        SimultaneousCompoundIndexedAnimation._java_defaults(self)
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        super(SimultaneousCompoundIndexedAnimation, self).__init__(animationBehavior)
        SimultaneousCompoundIndexedAnimation._init_fields(self)
        self.animationInterfaceArray = animationInterfaceArray
    

    @java_hints(frameIndex="int")
    def setFrame(self, frameIndex):
        indexedAnimation = None
        index = len(self.animationInterfaceArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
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
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            indexedAnimation = self.animationInterfaceArray[index]
            indexedAnimation.previousFrame()
    

    @java_hints(sequence="list[int]")
    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
    

    # throws Exception
    def nextFrame(self):
        index = len(self.animationInterfaceArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            self.animationInterfaceArray[index].nextFrame()
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        size = len(self.animationInterfaceArray)
        for index in range(0, size):
            self.animationInterfaceArray[index].paintXY(graphics, x, y)
    

    @java_hints(graphics="Graphics", x="int", y="int", z="int")
    def paintThreedXYZ(self, graphics, x, y, z):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        size = len(self.animationInterfaceArray)
        for index in range(0, size):
            self.animationInterfaceArray[index].paintThreedXYZ(graphics, x, y, z)
    

    def getAnimationInterfaceArray(self):
        from ab.org.allbinary.animation.Animation import Animation
        return self.animationInterfaceArray
    

    @java_hints(animationInterfaceArray="list[Animation]")
    def setAnimationInterfaceArray(self, animationInterfaceArray):
        from ab.org.allbinary.animation.Animation import Animation
        self.animationInterfaceArray = animationInterfaceArray
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil


