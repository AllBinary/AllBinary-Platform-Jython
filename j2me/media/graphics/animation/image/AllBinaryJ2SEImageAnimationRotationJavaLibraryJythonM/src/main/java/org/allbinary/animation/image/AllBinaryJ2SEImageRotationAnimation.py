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
class AllBinaryJ2SEImageRotationAnimation(ImageBaseRotationAnimation):
    def _java_defaults(self):
        vars(self).setdefault("imageRotationUtil", None)
        vars(self).setdefault("imageModifierUtil", None)
        vars(self).setdefault("realOriginalImage", None)
        vars(self).setdefault("originalImageArray", None)
        vars(self).setdefault("twoImages", None)
        vars(self).setdefault("imageToShow", None)
        vars(self).setdefault("bufferedImageIndex", 0)
        vars(self).setdefault("lastScaleX", 0.0)
        vars(self).setdefault("lastScaleY", 0.0)
        vars(self).setdefault("scaleX", 0.0)
        vars(self).setdefault("scaleY", 0.0)
        vars(self).setdefault("maxScaleX", 0.0)
        vars(self).setdefault("maxScaleY", 0.0)
        vars(self).setdefault("alphaProcessor", None)
        vars(self).setdefault("setColorProcessor", None)
        vars(self).setdefault("changeColorProcessor", None)
        vars(self).setdefault("scaleProcessor", None)

    def _init_fields(self):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.media.image.ImageModifierUtil import ImageModifierUtil
        from ab.org.allbinary.media.image.ImageRotationUtil import ImageRotationUtil
        self.imageRotationUtil = ImageRotationUtil.getInstance()
        self.imageModifierUtil = ImageModifierUtil.getInstanceOrCreate()
        if "realOriginalImage" not in vars(self): self.realOriginalImage = None
        self.originalImageArray = [None] * (1)
        self.twoImages = [None] * (2)
        if "imageToShow" not in vars(self): self.imageToShow = None
        if "bufferedImageIndex" not in vars(self): self.bufferedImageIndex = 0
        self.lastScaleX = 1.0
        self.lastScaleY = 1.0
        self.scaleX = 1.0
        self.scaleY = 1.0
        if "maxScaleX" not in vars(self): self.maxScaleX = 0.0
        if "maxScaleY" not in vars(self): self.maxScaleY = 0.0
        self.alphaProcessor = ModifierBaseProcessor.getInstance()
        self.setColorProcessor = ModifierBaseProcessor.getInstance()
        self.changeColorProcessor = ModifierBaseProcessor.getInstance()
        self.scaleProcessor = ScaleProcessor.getInstance()
    

    @java_hints(originalImage="Image", image="Image", angleInfo="AngleInfo", totalAngle="int", animationBehavior="AnimationBehavior")
    def __init__(self, originalImage, image, angleInfo, totalAngle, animationBehavior):
        AllBinaryJ2SEImageRotationAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.media.image.ImageCopyUtil import ImageCopyUtil
        super(AllBinaryJ2SEImageRotationAnimation, self).__init__(image, angleInfo, totalAngle, animationBehavior)
        AllBinaryJ2SEImageRotationAnimation._init_fields(self)
        self.realOriginalImage = originalImage
        self.originalImageArray[0] = originalImage
        self.imageToShow = image
        self.twoImages[0] = image
        self.twoImages.__setitem__(1, ImageCopyUtil.getInstance().createImageForRotation(image))
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.animation.image.SetColorProcessor import SetColorProcessor
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        changed = False
        if self.getBasicColorP() is None or int(self.getBasicColorP()) != int(basicColor):
            changed = True
        java_super_call(super(AllBinaryJ2SEImageRotationAnimation, self), "setBasicColorP", basicColor)
        if changed:
            self.setColorProcessor = SetColorProcessor.getInstance()
            self.updateImage()
    

    @java_hints(basicColor="BasicColor")
    def changeBasicColor(self, basicColor):
        from ab.org.allbinary.animation.image.ChangeColorProcessor import ChangeColorProcessor
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        changed = False
        if self.getChangeBasicColor() is None or int(self.getChangeBasicColor()) != int(basicColor):
            changed = True
        java_super_call(super(AllBinaryJ2SEImageRotationAnimation, self), "changeBasicColor", basicColor)
        if changed:
            self.changeColorProcessor = ChangeColorProcessor.getInstance()
            self.updateImage()
    

    @java_hints(alpha="int")
    def setAlpha(self, alpha):
        from ab.org.allbinary.animation.image.AlphaProcessor import AlphaProcessor
        changed = False
        if self.alphaP != alpha:
            changed = True
        java_super_call(super(AllBinaryJ2SEImageRotationAnimation, self), "setAlpha", alpha)
        if changed:
            self.alphaProcessor = AlphaProcessor.getInstance()
            self.updateImage()
    

    @java_hints(scaleX="float", scaleY="float")
    def setScale(self, scaleX, scaleY):
        self.scaleX = scaleX
        self.scaleY = scaleY
        if self.scaleX != self.lastScaleX or self.scaleY != self.lastScaleY:
            self.scaleProcessor.update(self.realOriginalImage, self.originalImageArray, self.twoImages, self.bufferedImageIndex, self.scaleX, self.scaleY, self.maxScaleX, self.maxScaleY)
            self.updateImage()
        self.lastScaleX = self.scaleX
        self.lastScaleY = self.scaleY
    

    @java_hints(maxScaleX="float", maxScaleY="float")
    def setMaxScale(self, maxScaleX, maxScaleY):
        self.maxScaleX = maxScaleX
        self.maxScaleY = maxScaleY
        self.scaleProcessor.update(self.realOriginalImage, self.originalImageArray, self.twoImages, self.bufferedImageIndex, self.scaleX, self.scaleY, self.maxScaleX, self.maxScaleY)
        self.updateImage()
    

    def nextRotation(self):
        java_super_call(super(AllBinaryJ2SEImageRotationAnimation, self), "nextRotation")
        self.updateImage()
    

    def previousRotation(self):
        java_super_call(super(AllBinaryJ2SEImageRotationAnimation, self), "previousRotation")
        self.updateImage()
    

    def updateImage(self):
        from ab.javax.microedition.lcdui.NullImage import NullImage
        self.imageRotationUtil.rotateImage(self.originalImageArray[0], self.twoImages[self.bufferedImageIndex], self.angleInfo.getAngle() + 90)
        self.alphaProcessor.updateAlpha(self.imageModifierUtil, NullImage.NULL_IMAGE, self.twoImages[self.bufferedImageIndex], 0, self.alphaP)
        self.setColorProcessor.updateColor(self.imageModifierUtil, NullImage.NULL_IMAGE, self.twoImages[self.bufferedImageIndex], 0, self.basicColor)
        self.changeColorProcessor.updateColor(self.imageModifierUtil, NullImage.NULL_IMAGE, self.twoImages[self.bufferedImageIndex], 0, self.changeBasicColorP)
        self.swap()
    

    @java_hints(index="int")
    def setFrame(self, index):
        java_super_call(super(AllBinaryJ2SEImageRotationAnimation, self), "setFrame", index)
        self.updateImage()
    

    def swap(self):
        self.imageToShow = self.twoImages[self.bufferedImageIndex]
        if self.bufferedImageIndex == 0:
            self.bufferedImageIndex = 1
        else:
            self.bufferedImageIndex = 0
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        graphics.drawImage(self.imageToShow, x, y, self.anchor)
    

    # throws Exception
    def close(self):
        from ab.org.allbinary.DisposalUtil import DisposalUtil
        java_super_call(super(AllBinaryJ2SEImageRotationAnimation, self), "close")
        disposalUtil = DisposalUtil.getInstance()
        size2 = len(self.twoImages)
        for index in range(0, size2):
            disposalUtil.disposeImage(self.twoImages[index])
        size = len(self.originalImageArray)
        for index in range(0, size):
            disposalUtil.disposeImage(self.originalImageArray[index])
        disposalUtil.disposeImage(self.realOriginalImage)
        disposalUtil.disposeImage(self.imageToShow)
    

    # throws Throwable
    def finalize(self):
        from ab.org.allbinary.DisposalUtil import DisposalUtil
        java_super_call(super(AllBinaryJ2SEImageRotationAnimation, self), "finalize")
        disposalUtil = DisposalUtil.getInstance()
        size2 = len(self.twoImages)
        for index in range(0, size2):
            disposalUtil.disposeImage(self.twoImages[index])
        size = len(self.originalImageArray)
        for index in range(0, size):
            disposalUtil.disposeImage(self.originalImageArray[index])
        disposalUtil.disposeImage(self.realOriginalImage)
        disposalUtil.disposeImage(self.imageToShow)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.DisposalUtil import DisposalUtil
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.media.image.ImageCopyUtil import ImageCopyUtil
# from org.allbinary.media.image.ImageModifierUtil import ImageModifierUtil
# from org.allbinary.media.image.ImageRotationUtil import ImageRotationUtil
from ab.org.allbinary.animation.image.ModifierBaseProcessor import ModifierBaseProcessor
from ab.org.allbinary.animation.image.ScaleProcessor import ScaleProcessor


