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
    @java_hints(anyType="object", animationBehavior="AnimationBehavior")
    def createAdjustedImageArrayRotationAnimationInfo(anyType, animationBehavior):
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        imageRotationAnimationInfo = anyType
        return AdjustedImageArrayRotationAnimation(imageRotationAnimationInfo.getImageArray(), imageRotationAnimationInfo.getAngleInfoP(), imageRotationAnimationInfo.getTotalAngle(), imageRotationAnimationInfo.getDx(), imageRotationAnimationInfo.getDy(), animationBehavior)
    

    # throws Exception
    @staticmethod
    @java_hints(imageArray="list[Image]", angleInfo="AngleInfo", totalAngle="int", animationBehavior="AnimationBehavior")
    def createAnimation(imageArray, angleInfo, totalAngle, animationBehavior):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        return AdjustedImageArrayRotationAnimation(imageArray, angleInfo, totalAngle, -imageArray[0].getWidth() >> 2, -imageArray[0].getHeight() >> 2, animationBehavior)
    

    @java_hints(imageArray="list[Image]", angleInfo="AngleInfo", totalAngle="int", dx="int", dy="int", animationBehavior="AnimationBehavior")
    def __init__(self, imageArray, angleInfo, totalAngle, dx, dy, animationBehavior):
        AdjustedImageArrayRotationAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        super(AdjustedImageArrayRotationAnimation, self).__init__(imageArray, angleInfo, totalAngle, animationBehavior)
        AdjustedImageArrayRotationAnimation._init_fields(self)
        self.init(dx, dy)
    

    # throws Exception
    @java_hints(dx="int", dy="int")
    def init(self, dx, dy):
        self.setDx(dx)
        self.setDy(dy)
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(AdjustedImageArrayRotationAnimation, self), "paintXY", graphics, (_jw if [_jw for _jw in (x + self.dx,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y + self.dy,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    @java_hints(dx="int")
    def setDx(self, dx):
        self.dx = dx
    

    def getDx(self):
        return self.dx
    

    @java_hints(dy="int")
    def setDy(self, dy):
        self.dy = dy
    

    def getDy(self):
        return self.dy
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.math.AngleInfo import AngleInfo


