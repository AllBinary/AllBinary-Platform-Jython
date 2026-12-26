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
class AllBinaryAndroidImageRotationAnimationFactory(BaseImageAnimationFactory):
    def _java_defaults(self):
        vars(self).setdefault("angleIncrement", 0)
        vars(self).setdefault("resizeCanvasForRotation", False)

    def _init_fields(self):
        if "angleIncrement" not in vars(self): self.angleIncrement = 0
        if "resizeCanvasForRotation" not in vars(self): self.resizeCanvasForRotation = False
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", width="int", height="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def createFactory(image, width, height, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        return AllBinaryAndroidImageRotationAnimationFactory(image, width, height, ((int((java_divide(AngleFactory.getInstance().TOTAL_ANGLE, GameConfigurationCentral.getInstance().getGameControlFidelity()))) + 32768) % 65536 - 32768), animationBehaviorFactory, False)
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", width="int", height="int", angleIncrement="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def createFactoryA(image, width, height, angleIncrement, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        return AllBinaryAndroidImageRotationAnimationFactory(image, width, height, angleIncrement, animationBehaviorFactory, False)
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", animationBehaviorFactory="AnimationBehaviorFactory")
    def createFactoryU(image, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        androidImageRotationAnimationFactory = AllBinaryAndroidImageRotationAnimationFactory(image, image.getWidth(), image.getHeight(), ((int((java_divide(AngleFactory.getInstance().TOTAL_ANGLE, GameConfigurationCentral.getInstance().getGameControlFidelity()))) + 32768) % 65536 - 32768), animationBehaviorFactory, False)
        androidImageRotationAnimationFactory.init(-image.getWidth() >> 2, -image.getHeight() >> 2)
        return androidImageRotationAnimationFactory
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", dx="int", dy="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def createFactoryDXYU(image, dx, dy, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        androidImageRotationAnimationFactory = AllBinaryAndroidImageRotationAnimationFactory(image, image.getWidth(), image.getHeight(), ((int((java_divide(AngleFactory.getInstance().TOTAL_ANGLE, GameConfigurationCentral.getInstance().getGameControlFidelity()))) + 32768) % 65536 - 32768), animationBehaviorFactory, False)
        androidImageRotationAnimationFactory.init(dx, dy)
        return androidImageRotationAnimationFactory
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", width="int", height="int", dx="int", dy="int", angleIncrement="int", animationBehaviorFactory="AnimationBehaviorFactory", resizeCanvasForRotation="bool")
    def createFactoryADXY(image, width, height, dx, dy, angleIncrement, animationBehaviorFactory, resizeCanvasForRotation):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        androidImageRotationAnimationFactory = AllBinaryAndroidImageRotationAnimationFactory(image, width, height, angleIncrement, animationBehaviorFactory, resizeCanvasForRotation)
        androidImageRotationAnimationFactory.init(dx, dy)
        return androidImageRotationAnimationFactory
    

    @java_hints(dx="int", dy="int")
    def init(self, dx, dy):
        self.animationFactoryInitializationVisitor.dx = dx
        self.animationFactoryInitializationVisitor.dy = dy
        self.animationFactoryInitializationVisitor.originalDx = dx
        self.animationFactoryInitializationVisitor.originalDy = dy
    

    @java_hints(image="Image", width="int", height="int", angleIncrement="int", animationBehaviorFactory="AnimationBehaviorFactory", resizeCanvasForRotation="bool")
    def __init__(self, image, width, height, angleIncrement, animationBehaviorFactory, resizeCanvasForRotation):
        AllBinaryAndroidImageRotationAnimationFactory._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        super(AllBinaryAndroidImageRotationAnimationFactory, self).__init__(image, PrimitiveIntUtil.getArrayInstance(), width, height, 0, 0, animationBehaviorFactory)
        AllBinaryAndroidImageRotationAnimationFactory._init_fields(self)
        self.angleIncrement = angleIncrement
        self.resizeCanvasForRotation = resizeCanvasForRotation
    

    # throws Exception
    def getCanvasImage(self):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.media.image.ImageCopyUtil import ImageCopyUtil
        features = Features.getInstance()
        if self.resizeCanvasForRotation and not (features.isDefault(OpenGLFeatureFactory.getInstance().OPENGL)):
            return ImageCopyUtil.getInstance().createImageScale(self.getImage(), 1.44, False)
        else:
            return self.getImage()
    

    # throws Exception
    @java_hints(instanceId="int")
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.image.AllBinaryFlickerAndroidImageRotationAnimation import AllBinaryFlickerAndroidImageRotationAnimation
        from ab.org.allbinary.animation.image.AllBinaryAdjustedAndroidImageRotationAnimation import AllBinaryAdjustedAndroidImageRotationAnimation
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.media.image.ImageCopyUtil import ImageCopyUtil
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        canvasImage = self.getCanvasImage()
        scaledImage = self.animationFactoryImageScaleUtil.createImage(canvasImage, self.animationFactoryInitializationVisitor.width, self.animationFactoryInitializationVisitor.height, self.scaleProperties.scaleWidth, self.scaleProperties.scaleHeight)
        copyOfScaledImage = ImageCopyUtil.getInstance().createImage(scaledImage)
        if self.animationFactoryInitializationVisitor.dx != 0 or self.animationFactoryInitializationVisitor.dy != 0:
            self.animationFactoryImageScaleUtil.processAdjust(self)
            return AllBinaryAdjustedAndroidImageRotationAnimation(scaledImage, copyOfScaledImage, AngleInfo.getInstance(self.angleIncrement), AngleFactory.getInstance().TOTAL_ANGLE, self.animationFactoryInitializationVisitor.dx, self.animationFactoryInitializationVisitor.dy, self.animationBehaviorFactory.getOrCreateInstance())
        else:
            return AllBinaryFlickerAndroidImageRotationAnimation(scaledImage, copyOfScaledImage, AngleInfo.getInstance(self.angleIncrement), AngleFactory.getInstance().TOTAL_ANGLE, self.animationBehaviorFactory.getOrCreateInstance())
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.media.image.ImageCopyUtil import ImageCopyUtil
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.math.AngleInfo import AngleInfo


