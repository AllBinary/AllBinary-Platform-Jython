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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.image.BaseImageAnimationFactory import BaseImageAnimationFactory


@java_inherited_overloads
class AllBinaryArrayImageRotationAnimationFactory(BaseImageAnimationFactory):
    def _java_defaults(self):
        vars(self).setdefault("imageArray", None)
        vars(self).setdefault("angleIncrement", 0)

    def _init_fields(self):
        from ab.javax.microedition.lcdui.NullImage import NullImage
        self.imageArray = NullImage.NULL_IMAGE_ARRAY
        if "angleIncrement" not in vars(self): self.angleIncrement = 0
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", dx="int", dy="int")
    def createFactory(image, dx, dy):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        arrayImageRotationAnimationFactory = AllBinaryArrayImageRotationAnimationFactory(image, image.getWidth(), image.getHeight(), java_divide(AngleFactory.getInstance().TOTAL_ANGLE, GameConfigurationCentral.getInstance().getGameControlFidelity()), AnimationBehaviorFactory.getInstance())
        arrayImageRotationAnimationFactory.initDXY(dx, dy)
        return arrayImageRotationAnimationFactory
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", dx="int", dy="int", angleIncrement="int")
    def createFactoryA(image, dx, dy, angleIncrement):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        arrayImageRotationAnimationFactory = AllBinaryArrayImageRotationAnimationFactory(image, image.getWidth(), image.getHeight(), angleIncrement, AnimationBehaviorFactory.getInstance())
        arrayImageRotationAnimationFactory.initDXY(dx, dy)
        return arrayImageRotationAnimationFactory
    

    @java_hints(image="Image", width="int", height="int", angleIncrement="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def __init__(self, image, width, height, angleIncrement, animationBehaviorFactory):
        AllBinaryArrayImageRotationAnimationFactory._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        super(AllBinaryArrayImageRotationAnimationFactory, self).__init__(image, PrimitiveIntUtil.getArrayInstance(), width, height, 0, 0, animationBehaviorFactory)
        AllBinaryArrayImageRotationAnimationFactory._init_fields(self)
        self.angleIncrement = angleIncrement
        self.init()
    

    # throws Exception
    def init(self):
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.media.image.ImageToRotationImageArrayUtil import ImageToRotationImageArrayUtil
        self.setImageArray(ImageToRotationImageArrayUtil.getInstance().generate(self.getImage(), self.getAngleIncrement(), AngleFactory.getInstance().TOTAL_ANGLE))
    

    @java_hints(dx="int", dy="int")
    def initDXY(self, dx, dy):
        self.animationFactoryInitializationVisitor.dx = dx
        self.animationFactoryInitializationVisitor.dy = dy
        self.animationFactoryInitializationVisitor.originalDx = dx
        self.animationFactoryInitializationVisitor.originalDy = dy
    

    # throws Exception
    @java_hints(instanceId="int")
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.image.ImageArrayRotationAnimation import ImageArrayRotationAnimation
        from ab.org.allbinary.animation.image.AdjustedImageArrayRotationAnimation import AdjustedImageArrayRotationAnimation
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        scaledImageArray = [None] * (len(self.imageArray))
        size = len(scaledImageArray)
        image = self.getImage()
        for index in range(0, size):
            scaledImageArray[index] = self.animationFactoryImageScaleUtil.createImage(image, image.getWidth(), image.getHeight(), self.scaleProperties.scaleWidth, self.scaleProperties.scaleHeight)
        if self.animationFactoryInitializationVisitor.dx != 0 or self.animationFactoryInitializationVisitor.dy != 0:
            self.animationFactoryImageScaleUtil.processAdjust(self)
            return AdjustedImageArrayRotationAnimation(scaledImageArray, AngleInfo.getInstance(((int(self.getAngleIncrement()) + 32768) % 65536 - 32768)), AngleFactory.getInstance().TOTAL_ANGLE, self.animationFactoryInitializationVisitor.dx, self.animationFactoryInitializationVisitor.dy, self.animationBehaviorFactory.getOrCreateInstance())
        else:
            return ImageArrayRotationAnimation(scaledImageArray, AngleInfo.getInstance(((int(self.getAngleIncrement()) + 32768) % 65536 - 32768)), AngleFactory.getInstance().TOTAL_ANGLE, self.animationBehaviorFactory.getOrCreateInstance())
    

    @java_hints(imageArray="list[Image]")
    def setImageArray(self, imageArray):
        from ab.javax.microedition.lcdui.Image import Image
        self.imageArray = imageArray
    

    def getAngleIncrement(self):
        return self.angleIncrement
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.media.image.ImageToRotationImageArrayUtil import ImageToRotationImageArrayUtil


