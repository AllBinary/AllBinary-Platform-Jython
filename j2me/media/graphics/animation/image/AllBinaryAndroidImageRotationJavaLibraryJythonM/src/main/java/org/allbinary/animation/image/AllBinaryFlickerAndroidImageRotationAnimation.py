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
from ab.org.allbinary.animation.image.ImageBaseRotationAnimation import ImageBaseRotationAnimation


@java_inherited_overloads
class AllBinaryFlickerAndroidImageRotationAnimation(ImageBaseRotationAnimation):
    def _java_defaults(self):
        vars(self).setdefault("imageModifierUtil", None)
        vars(self).setdefault("androidImageUtil", None)
        vars(self).setdefault("matrix", None)
        vars(self).setdefault("halfWidth", 0)
        vars(self).setdefault("halfHeight", 0)
        vars(self).setdefault("increment", 0)
        vars(self).setdefault("originalImage", None)

    def _init_fields(self):
        from ab.android.graphics.Matrix import Matrix
        from ab.org.allbinary.media.image.AndroidImageUtil import AndroidImageUtil
        from ab.org.allbinary.media.image.ImageModifierUtil import ImageModifierUtil
        self.imageModifierUtil = ImageModifierUtil.getInstanceOrCreate()
        self.androidImageUtil = AndroidImageUtil.getInstance()
        self.matrix = Matrix()
        if "halfWidth" not in vars(self): self.halfWidth = 0
        if "halfHeight" not in vars(self): self.halfHeight = 0
        if "increment" not in vars(self): self.increment = 0
        if "originalImage" not in vars(self): self.originalImage = None
    

    @java_hints(originalImage="Image", image="Image", angleInfo="AngleInfo", totalAngle="int", animationBehavior="AnimationBehavior")
    def __init__(self, originalImage, image, angleInfo, totalAngle, animationBehavior):
        AllBinaryFlickerAndroidImageRotationAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        super(AllBinaryFlickerAndroidImageRotationAnimation, self).__init__(image, angleInfo, totalAngle, animationBehavior)
        AllBinaryFlickerAndroidImageRotationAnimation._init_fields(self)
        self.originalImage = originalImage
        self.halfWidth = (image.getWidth() >> 1)
        self.halfHeight = (image.getHeight() >> 1)
        self.increment = ((int((self.angleInfo.getAngleIncrementInfo().getAngleIncrement())) + 32768) % 65536 - 32768)
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        changed = False
        if self.getBasicColorP() is None or int(self.getBasicColorP()) != int(basicColor):
            self.imageModifierUtil.setColor(self.originalImage, self.getImage(), 0, basicColor)
            changed = True
        java_super_call(super(AllBinaryFlickerAndroidImageRotationAnimation, self), "setBasicColorP", basicColor)
        if changed:
            self.matrix.setRotate(0.0, float(self.halfWidth), float(self.halfHeight))
            self.updateImage()
    

    @java_hints(basicColor="BasicColor")
    def changeBasicColor(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.setBasicColorP(basicColor)
    

    @java_hints(alpha="int")
    def setAlpha(self, alpha):
        changed = False
        if self.alphaP != alpha:
            changed = True
        java_super_call(super(AllBinaryFlickerAndroidImageRotationAnimation, self), "setAlpha", alpha)
        self.imageModifierUtil.setAlpha(self.originalImage, self.getImage(), 0, self.alphaP)
        if changed:
            self.matrix.setRotate(0.0, float(self.halfWidth), float(self.halfHeight))
            self.updateImage()
    

    def nextRotation(self):
        java_super_call(super(AllBinaryFlickerAndroidImageRotationAnimation, self), "nextRotation")
        self.matrix.setRotate(float(self.increment), float(self.halfWidth), float(self.halfHeight))
        self.updateImage()
    

    def previousRotation(self):
        java_super_call(super(AllBinaryFlickerAndroidImageRotationAnimation, self), "previousRotation")
        self.matrix.setRotate(float(-self.increment), float(self.halfWidth), float(self.halfHeight))
        self.updateImage()
    

    def updateImage(self):
        self.androidImageUtil.rotate(self.getImage(), self.originalImage, self.matrix, self.imageModifierUtil.paint)
    

    @java_hints(index="int")
    def setFrame(self, index):
        currentFrame = self.circularIndexUtil.getIndex()
        self.circularIndexUtil.setIndex(index)
        newFrame = self.circularIndexUtil.getIndex()
        self.angleInfo.adjustAngle(newFrame)
        self.matrix.setRotate(float(((_jw if [_jw for _jw in (newFrame - currentFrame,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))) * float(self.increment), float(self.halfWidth), float(self.halfHeight))
        self.updateImage()
# from android.graphics.Matrix import Matrix
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.media.image.AndroidImageUtil import AndroidImageUtil
# from org.allbinary.media.image.ImageModifierUtil import ImageModifierUtil


