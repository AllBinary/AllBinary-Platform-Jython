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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.animation.image.ImageArrayRotationAnimation import ImageArrayRotationAnimation


#TWB - Adjustments should be done in the resource creation and not at the animation level
@java_inherited_overloads
class AdjustedImageArrayRotationAnimation(ImageArrayRotationAnimation):
    def _java_defaults(self):
        vars(self).setdefault("dx", 0)
        vars(self).setdefault("dy", 0)

    def _init_fields(self):
        if "dx" not in vars(self): self.dx = 0
        if "dy" not in vars(self): self.dy = 0
    

    # throws Exception
    @staticmethod
    def createAdjustedImageArrayRotationAnimationInfo(anyType, animationBehavior):
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        imageRotationAnimationInfo = anyType
        return AdjustedImageArrayRotationAnimation(imageRotationAnimationInfo.getImageArray(), imageRotationAnimationInfo.getAngleInfoP(), imageRotationAnimationInfo.getTotalAngle(), imageRotationAnimationInfo.getDx(), imageRotationAnimationInfo.getDy(), animationBehavior)
    

    # throws Exception
    @staticmethod
    def createAnimation(imageArray, angleInfo, totalAngle, animationBehavior):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        return AdjustedImageArrayRotationAnimation(imageArray, angleInfo, totalAngle, -imageArray[0].getWidth() >> 2, -imageArray[0].getHeight() >> 2, animationBehavior)
    

    def __init__(self, imageArray, angleInfo, totalAngle, dx, dy, animationBehavior):
        AdjustedImageArrayRotationAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        super(AdjustedImageArrayRotationAnimation, self).__init__(imageArray, angleInfo, totalAngle, animationBehavior)
        AdjustedImageArrayRotationAnimation._init_fields(self)
        self.init(dx, dy)
    

    # throws Exception
    def init(self, dx, dy):
        self.setDx(dx)
        self.setDy(dy)
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(AdjustedImageArrayRotationAnimation, self), "paintXY", graphics, x + self.dx, y + self.dy)
    

    def setDx(self, dx):
        self.dx = dx
    

    def getDx(self):
        return self.dx
    

    def setDy(self, dy):
        self.dy = dy
    

    def getDy(self):
        return self.dy
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.math.AngleInfo import AngleInfo


