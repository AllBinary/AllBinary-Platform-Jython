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
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.image.BaseImageAnimationFactory import BaseImageAnimationFactory


@java_inherited_overloads
class AllBinaryJ2SEImageRotationAnimationFactory(BaseImageAnimationFactory):
    def _java_defaults(self):
        vars(self).setdefault("angleIncrementP", 0)
        vars(self).setdefault("resizeCanvasForRotation", False)

    def _init_fields(self):
        if "angleIncrementP" not in vars(self): self.angleIncrementP = 0
        if "resizeCanvasForRotation" not in vars(self): self.resizeCanvasForRotation = False
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", width="int", height="int", dx="int", dy="int", angleIncrement="int", animationBehaviorFactory="AnimationBehaviorFactory", resizeCanvasForRotation="bool")
    def createDXY(image, width, height, dx, dy, angleIncrement, animationBehaviorFactory, resizeCanvasForRotation):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        imageRotationAnimationFactory = AllBinaryJ2SEImageRotationAnimationFactory(image, width, height, angleIncrement, animationBehaviorFactory, resizeCanvasForRotation)
        imageRotationAnimationFactory.animationFactoryInitializationVisitor.dx = dx
        imageRotationAnimationFactory.animationFactoryInitializationVisitor.dy = dy
        imageRotationAnimationFactory.animationFactoryInitializationVisitor.originalDx = dx
        imageRotationAnimationFactory.animationFactoryInitializationVisitor.originalDy = dy
        return imageRotationAnimationFactory
    

    @java_hints(image="Image", width="int", height="int", angleIncrement="int", animationBehaviorFactory="AnimationBehaviorFactory", resizeCanvasForRotation="bool")
    def __init__(self, image, width, height, angleIncrement, animationBehaviorFactory, resizeCanvasForRotation):
        AllBinaryJ2SEImageRotationAnimationFactory._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        super(AllBinaryJ2SEImageRotationAnimationFactory, self).__init__(image, PrimitiveIntUtil.getArrayInstance(), width, height, 0, 0, animationBehaviorFactory)
        AllBinaryJ2SEImageRotationAnimationFactory._init_fields(self)
        self.angleIncrementP = angleIncrement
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
        from ab.org.allbinary.animation.image.AllBinaryJ2SEImageRotationAnimation import AllBinaryJ2SEImageRotationAnimation
        from ab.org.allbinary.animation.image.AllBinaryAdjustedJ2SEImageRotationAnimation import AllBinaryAdjustedJ2SEImageRotationAnimation
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.graphics.opengles.OpenGLUtil import OpenGLUtil
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.media.image.ImageCopyUtil import ImageCopyUtil
        imageCopyUtil = ImageCopyUtil.getInstance()
        canvasImage = self.getCanvasImage()
        scaledImage = self.animationFactoryImageScaleUtil.createImage(canvasImage, self.animationFactoryInitializationVisitor.width, self.animationFactoryInitializationVisitor.height, self.scaleProperties.scaleWidth, self.scaleProperties.scaleHeight)
        openGLUtil = OpenGLUtil.getInstance()
        scaledImage = openGLUtil.addImage(scaledImage)
        copyOfScaledImage = imageCopyUtil.createImageForRotation(scaledImage)
        if self.animationFactoryInitializationVisitor.dx != 0 or self.animationFactoryInitializationVisitor.dy != 0:
            self.animationFactoryImageScaleUtil.processAdjust(self)
            return AllBinaryAdjustedJ2SEImageRotationAnimation(scaledImage, copyOfScaledImage, AngleInfo.getInstance(self.angleIncrementP), AngleFactory.getInstance().TOTAL_ANGLE, self.animationFactoryInitializationVisitor.dx, self.animationFactoryInitializationVisitor.dy, self.animationBehaviorFactory.getOrCreateInstance())
        else:
            return AllBinaryJ2SEImageRotationAnimation(scaledImage, copyOfScaledImage, AngleInfo.getInstance(self.angleIncrementP), AngleFactory.getInstance().TOTAL_ANGLE, self.animationBehaviorFactory.getOrCreateInstance())
    

    def getAngleIncrement(self):
        return self.angleIncrementP
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.graphics.opengles.OpenGLUtil import OpenGLUtil
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.media.image.ImageCopyUtil import ImageCopyUtil


