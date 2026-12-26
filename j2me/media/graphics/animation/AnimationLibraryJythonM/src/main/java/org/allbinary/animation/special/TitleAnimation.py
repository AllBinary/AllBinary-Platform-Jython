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
# package org.allbinary.animation.special

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import time
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.special.SpecialAnimation import SpecialAnimation


@java_inherited_overloads
class TitleAnimation(SpecialAnimation):
    def _java_defaults(self):
        vars(self).setdefault("systemWrapper", None)
        vars(self).setdefault("deltaX", 0.0)
        vars(self).setdefault("deltaY", 0.0)
        vars(self).setdefault("deltaZ", 0.0)
        vars(self).setdefault("basicColorArray", None)
        vars(self).setdefault("dxArray", None)
        vars(self).setdefault("dyArray", None)
        vars(self).setdefault("widthP", 0)
        vars(self).setdefault("animationInterfaceArray", None)
        vars(self).setdefault("sizeP", 0)
        vars(self).setdefault("y", 0)
        vars(self).setdefault("lastFrameStartTime", 0)
        vars(self).setdefault("displayInfoSingleton", None)
        vars(self).setdefault("CLEAR_COLOR", None)

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.logic.ABSystemWrapper import ABSystemWrapper
        self.systemWrapper = ABSystemWrapper.getInstance()
        if "deltaX" not in vars(self): self.deltaX = 0.0
        if "deltaY" not in vars(self): self.deltaY = 0.0
        if "deltaZ" not in vars(self): self.deltaZ = 0.0
        if "basicColorArray" not in vars(self): self.basicColorArray = None
        if "dxArray" not in vars(self): self.dxArray = None
        if "dyArray" not in vars(self): self.dyArray = None
        if "widthP" not in vars(self): self.widthP = 0
        if "animationInterfaceArray" not in vars(self): self.animationInterfaceArray = None
        if "sizeP" not in vars(self): self.sizeP = 0
        if "y" not in vars(self): self.y = 0
        if "lastFrameStartTime" not in vars(self): self.lastFrameStartTime = 0
        self.displayInfoSingleton = DisplayInfoSingleton.getInstance()
        self.CLEAR_COLOR = BasicColorFactory.getInstance().CLEAR_COLOR
    

    @staticmethod
    @java_hints(animationInterfaceArray="list[IndexedAnimation]", basicColorArray="list[BasicColor]", dxArray="list[int]", dyArray="list[int]", y="int", width="int")
    def createAnimation(animationInterfaceArray, basicColorArray, dxArray, dyArray, y, width):
        from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
        from ab.org.allbinary.animation.IndexedAnimationBehavior import IndexedAnimationBehavior
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return TitleAnimation(animationInterfaceArray, basicColorArray, dxArray, dyArray, y, width, IndexedAnimationBehavior(1, 250))
    

    @java_hints(animationInterfaceArray="list[IndexedAnimation]", basicColorArray="list[BasicColor]", dxArray="list[int]", dyArray="list[int]", y="int", width="int", animationBehavior="AnimationBehavior")
    def __init__(self, animationInterfaceArray, basicColorArray, dxArray, dyArray, y, width, animationBehavior):
        TitleAnimation._java_defaults(self)
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(TitleAnimation, self).__init__(animationBehavior)
        TitleAnimation._init_fields(self)
        self.lastFrameStartTime = self.systemWrapper.currentTimeMillis()
        self.animationInterfaceArray = animationInterfaceArray
        self.sizeP = len(self.animationInterfaceArray)
        self.basicColorArray = basicColorArray
        self.dxArray = dxArray
        self.dyArray = dyArray
        self.y = y
        self.widthP = width
        self.reset()
    

    def nextFrame(self):
        from ab.org.allbinary.animation.IndexedAnimationBehavior import IndexedAnimationBehavior
        currentTime = self.systemWrapper.currentTimeMillis()
        totalTimeElapsed = (_jw if [_jw for _jw in (currentTime - self.lastFrameStartTime,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        indexedAnimationBehavior = self.getAnimationBehavior()
        if totalTimeElapsed > indexedAnimationBehavior.frameDelayTime:
            self.previousFrame()
            self.lastFrameStartTime = currentTime
        if self.animationInterfaceArray[0].getFrame() == 0:
            indexedAnimationBehavior.loopIndex = indexedAnimationBehavior.loopIndex + 1 if indexedAnimationBehavior.loopIndex != 2147483647 else -2147483648
    

    def isComplete(self):
        from ab.org.allbinary.animation.IndexedAnimationBehavior import IndexedAnimationBehavior
        indexedAnimationBehavior = self.getAnimationBehavior()
        if indexedAnimationBehavior.loopTotal == -1 or indexedAnimationBehavior.loopIndex < indexedAnimationBehavior.loopTotal or self.getFrame() != 0:
            return False
        else:
            return True
    

    @java_hints(sequence="list[int]")
    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
    

    def getSize(self):
        return self.animationInterfaceArray[0].getSize()
    

    def getFrame(self):
        return self.animationInterfaceArray[0].getFrame()
    

    @java_hints(frame="int")
    def setFrame(self, frame):
        for index in range(0, self.sizeP):
            self.animationInterfaceArray[index].setFrame(frame)
    

    def setLastFrame(self):
        self.setFrame((_jw if [_jw for _jw in (self.getSize() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    def reset(self):
        from ab.org.allbinary.animation.IndexedAnimationBehavior import IndexedAnimationBehavior
        self.setLastFrame()
        indexedAnimationBehavior = (self.getAnimationBehavior())
        indexedAnimationBehavior.reset()
    

    def previousFrame(self):
        for index in range(0, self.sizeP):
            self.animationInterfaceArray[index].previousFrame()
    

    @java_hints(graphics="Graphics", frame="int", x="int", y="int")
    def paintFrameXY(self, graphics, frame, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.setFrame(frame)
        self.paintXY(graphics, x, y)
    

    @java_hints(graphics="Graphics", ax="int", ay="int")
    def paintXY(self, graphics, ax, ay):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        x = 0
        if self.widthP != -2147483648:
            x = (java_divide((self.displayInfoSingleton.getLastWidth() - self.widthP), 2))
        deltaX = 0
        deltaY = 0
        for index in range(0, self.sizeP):
            deltaX = (_jw if [_jw for _jw in (self.dxArray[index] + x,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            deltaY = (_jw if [_jw for _jw in (self.dyArray[index] + self.y,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if self.basicColorArray[index] is not self.CLEAR_COLOR:
                self.basicSetColorUtil.setBasicColorP(graphics, self.basicColorArray[index])
            self.animationInterfaceArray[index].paintXY(graphics, deltaX, deltaY)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.animation.IndexedAnimation import IndexedAnimation
# from org.allbinary.animation.IndexedAnimationBehavior import IndexedAnimationBehavior
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.logic.ABSystemWrapper import ABSystemWrapper
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil


