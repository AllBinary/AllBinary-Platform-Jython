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
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.image.ImageArrayBaseRotationAnimation import ImageArrayBaseRotationAnimation


@java_inherited_overloads
class ImageArrayRotationAnimation(ImageArrayBaseRotationAnimation):
    def _java_defaults(self):
        vars(self).setdefault("expectedTotalFrames", 0)

    def _init_fields(self):
        if "expectedTotalFrames" not in vars(self): self.expectedTotalFrames = 0
    

    # throws Exception
    @staticmethod
    @java_hints(anyType="object", animationBehavior="AnimationBehavior")
    def createAnimation(anyType, animationBehavior):
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        imageRotationAnimationInfo = anyType
        return ImageArrayRotationAnimation(imageRotationAnimationInfo.getImageArray(), imageRotationAnimationInfo.getAngleInfoP(), imageRotationAnimationInfo.getTotalAngle(), animationBehavior)
    

    @java_hints(imageArray="list[Image]", angleInfo="AngleInfo", totalAngle="int", animationBehavior="AnimationBehavior")
    def __init__(self, imageArray, angleInfo, totalAngle, animationBehavior):
        ImageArrayRotationAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        super(ImageArrayRotationAnimation, self).__init__(imageArray, angleInfo, animationBehavior)
        ImageArrayRotationAnimation._init_fields(self)
        self.initImageArray(imageArray, angleInfo, totalAngle)
    

    # throws Exception
    @java_hints(imageArray="list[Image]", angleInfo="AngleInfo", totalAngle="int")
    def initImageArray(self, imageArray, angleInfo, totalAngle):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        self.expectedTotalFrames = java_divide(totalAngle, self.angleInfo.getAngleIncrementInfo().getAngleIncrement())
        self.angleInfo.adjustAngle(0)
        if self.expectedTotalFrames != self.getSize():
            raise Exception("Wrong Number of Frames")
    

    @java_hints(imageArray="list[Image]")
    def setImageArray(self, imageArray):
        from ab.javax.microedition.lcdui.Image import Image
        java_super_call(super(ImageArrayRotationAnimation, self), "setImageArray", imageArray)
        self.angleInfo.adjustAngle(0)
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.math.AngleInfo import AngleInfo


