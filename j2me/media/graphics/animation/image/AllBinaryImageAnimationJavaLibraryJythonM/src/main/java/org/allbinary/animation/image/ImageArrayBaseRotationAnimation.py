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
from ab.org.allbinary.animation.RotationAnimation import RotationAnimation


@java_inherited_overloads
class ImageArrayBaseRotationAnimation(RotationAnimation):
    def _java_defaults(self):
        vars(self).setdefault("imageModifierUtil", None)
        vars(self).setdefault("originalImageArray", None)
        vars(self).setdefault("imageArray", None)
        vars(self).setdefault("currentImage", None)
        vars(self).setdefault("totalFrames", 0)
        vars(self).setdefault("anchor", 0)

    def _init_fields(self):
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.media.image.ImageModifierUtil import ImageModifierUtil
        self.imageModifierUtil = ImageModifierUtil.getInstanceOrCreate()
        if "originalImageArray" not in vars(self): self.originalImageArray = None
        self.imageArray = NullImage.NULL_IMAGE_ARRAY
        if "currentImage" not in vars(self): self.currentImage = None
        if "totalFrames" not in vars(self): self.totalFrames = 0
        self.anchor = Anchor.TOP_LEFT
    

    @java_hints(originalImageArray="list[Image]", angleInfo="AngleInfo", animationBehavior="AnimationBehavior")
    def __init__(self, originalImageArray, angleInfo, animationBehavior):
        ImageArrayBaseRotationAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        super(ImageArrayBaseRotationAnimation, self).__init__(angleInfo, CircularIndexUtil.createInstance(java_divide(360, angleInfo.getAngleIncrementInfo().getAngleIncrement())), animationBehavior)
        ImageArrayBaseRotationAnimation._init_fields(self)
        self.originalImageArray = originalImageArray
        self.setImageArray(self.imageModifierUtil.getImageArray(originalImageArray))
        self.currentImage = self.imageArray[self.circularIndexUtil.getIndex()]
    

    # throws Exception
    def getAnimationSize(self):
        return self.getSize()
    

    @java_hints(alpha="int")
    def setAlpha(self, alpha):
        if self.alphaP != alpha:
            java_super_call(super(ImageArrayBaseRotationAnimation, self), "setAlpha", alpha)
            self.imageModifierUtil.reset()
            index = self.circularIndexUtil.getIndex()
            self.imageModifierUtil.setAlpha(self.originalImageArray[index], self.imageArray[index], index, self.alphaP)
    

    def nextRotation(self):
        java_super_call(super(ImageArrayBaseRotationAnimation, self), "nextRotation")
        index = self.circularIndexUtil.getIndex()
        self.imageModifierUtil.setAlpha(self.originalImageArray[index], self.imageArray[index], index, self.alphaP)
        self.currentImage = self.imageArray[index]
    

    def previousRotation(self):
        java_super_call(super(ImageArrayBaseRotationAnimation, self), "previousRotation")
        index = self.circularIndexUtil.getIndex()
        self.imageModifierUtil.setAlpha(self.originalImageArray[index], self.imageArray[index], index, self.alphaP)
        self.currentImage = self.imageArray[index]
    

    @java_hints(index2="int")
    def setFrame(self, index2):
        java_super_call(super(ImageArrayBaseRotationAnimation, self), "setFrame", index2)
        index = self.circularIndexUtil.getIndex()
        self.imageModifierUtil.setAlpha(self.originalImageArray[index], self.imageArray[index], index, self.alphaP)
        self.currentImage = self.imageArray[index]
    

    @java_hints(sequence="list[int]")
    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
    

    @java_hints(imageArray="list[Image]")
    def setImageArray(self, imageArray):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        self.imageArray = imageArray
        self.totalFrames = len(imageArray)
        self.circularIndexUtil = CircularIndexUtil.createInstance(self.totalFrames)
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        graphics.drawImage(self.currentImage, x, y, self.anchor)
    

    # throws Exception
    def close(self):
        from ab.org.allbinary.DisposalUtil import DisposalUtil
        disposalUtil = DisposalUtil.getInstance()
        size2 = len(self.imageArray)
        for index in range(0, size2):
            disposalUtil.disposeImage(self.imageArray[index])
        size = len(self.originalImageArray)
        for index in range(0, size):
            disposalUtil.disposeImage(self.originalImageArray[index])
        disposalUtil.disposeImage(self.currentImage)
    

    # throws Throwable
    def finalize(self):
        from ab.org.allbinary.DisposalUtil import DisposalUtil
        disposalUtil = DisposalUtil.getInstance()
        size2 = len(self.imageArray)
        for index in range(0, size2):
            disposalUtil.disposeImage(self.imageArray[index])
        size = len(self.originalImageArray)
        for index in range(0, size):
            disposalUtil.disposeImage(self.originalImageArray[index])
        disposalUtil.disposeImage(self.currentImage)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.DisposalUtil import DisposalUtil
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.media.image.ImageModifierUtil import ImageModifierUtil
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil


