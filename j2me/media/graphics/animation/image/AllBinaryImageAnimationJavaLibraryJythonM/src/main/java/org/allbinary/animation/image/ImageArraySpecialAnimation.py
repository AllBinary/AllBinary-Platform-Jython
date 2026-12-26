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
# package org.allbinary.animation.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.special.SpecialAnimationInterface import SpecialAnimationInterface
from ab.org.allbinary.animation.image.ImageArrayAnimation import ImageArrayAnimation


@java_inherited_overloads
class ImageArraySpecialAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(ImageArrayAnimation, SpecialAnimationInterface))
    def _java_defaults(self):
        vars(self).setdefault("timeDelayHelper", None)
        vars(self).setdefault("loopCount", 0)
        vars(self).setdefault("loopCountTotal", 0)

    def _init_fields(self):
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.timeDelayHelper = TimeDelayHelper(270)
        self.loopCount = 0
        self.loopCountTotal = 1
    

    @java_hints(imageArray="list[Image]", animationBehavior="AnimationBehavior")
    def __init__(self, imageArray, animationBehavior):
        ImageArraySpecialAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        super(ImageArraySpecialAnimation, self).__init__(imageArray, animationBehavior)
        ImageArraySpecialAnimation._init_fields(self)
        self.reset()
    

    def getLoopCount(self):
        return self.loopCount
    

    def setLastFrame(self):
        self.circularIndexUtil.setIndex(self.circularIndexUtil.getSize() - 1)
    

    def reset(self):
        self.setFrame(self.getSize() - 1)
        self.loopCount = 0
    

    def nextFrame(self):
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        if self.getFrame() > 0:
            if self.timeDelayHelper.isTime(GameTickTimeDelayHelperFactory.getInstance().startTime):
                self.previousFrame()
                if self.getFrame() == 0:
                    self.loopCount = self.loopCount + 1 if self.loopCount != 2147483647 else -2147483648
    

    def isComplete(self):
        if self.loopCount < self.loopCountTotal or self.getFrame() != 0:
            return False
        else:
            return True
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        x = DisplayInfoSingleton.getInstance().getLastHalfWidth() - (self.getImage(self.circularIndexUtil.getIndex()).getWidth() >> 1)
        y = 5
        java_super_call(super(ImageArraySpecialAnimation, self), "paintXY", graphics, x, y)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


