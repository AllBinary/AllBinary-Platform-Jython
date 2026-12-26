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
class VectorToImageArrayRotationAnimationFactory(BaseImageAnimationFactory):
    def _java_defaults(self):
        vars(self).setdefault("imageArray", None)
        vars(self).setdefault("angleIncrement", 0)

    def _init_fields(self):
        from ab.javax.microedition.lcdui.NullImage import NullImage
        self.imageArray = NullImage.NULL_IMAGE_ARRAY
        if "angleIncrement" not in vars(self): self.angleIncrement = 0
    

    @java_hints(vectorInfo="VectorInfo", basicColor="BasicColor", animationBehaviorFactory="AnimationBehaviorFactory")
    def __init__(self, vectorInfo, basicColor, animationBehaviorFactory):
        VectorToImageArrayRotationAnimationFactory._java_defaults(self)
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.animation.VectorAnimation import VectorAnimation
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.image.AnimationFrameToImageUtil import AnimationFrameToImageUtil
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        from ab.org.allbinary.vector.VectorInfo import VectorInfo
        super(VectorToImageArrayRotationAnimationFactory, self).__init__(AnimationFrameToImageUtil.getInstance().getInstanceTranslate(vectorInfo.getWidth(), vectorInfo.getHeight(), VectorAnimation.createVectorAnimation(vectorInfo.getPoints(), basicColor, animationBehaviorFactory.getOrCreateInstance())), PrimitiveIntUtil.getArrayInstance(), 0, 0, 0, 0, animationBehaviorFactory)
        VectorToImageArrayRotationAnimationFactory._init_fields(self)
        self.init()
    

    # throws Exception
    def init(self):
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.media.image.ImageToRotationImageArrayUtil import ImageToRotationImageArrayUtil
        angleFactory = AngleFactory.getInstance()
        self.angleIncrement = java_divide(angleFactory.TOTAL_ANGLE, GameConfigurationCentral.getInstance().getGameControlFidelity())
        self.imageArray = ImageToRotationImageArrayUtil.getInstance().generate(self.getImage(), self.getAngleIncrement(), angleFactory.TOTAL_ANGLE)
    

    # throws Exception
    @java_hints(instanceId="int")
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.image.AdjustedImageArrayRotationAnimation import AdjustedImageArrayRotationAnimation
        from ab.org.allbinary.animation.image.AdjustedImageArrayRotationAnimation import AdjustedImageArrayRotationAnimation
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        if self.animationFactoryInitializationVisitor.dx != 0 or self.animationFactoryInitializationVisitor.dy != 0:
            return AdjustedImageArrayRotationAnimation(self.imageArray, AngleInfo.getInstance(((int(self.getAngleIncrement()) + 32768) % 65536 - 32768)), AngleFactory.getInstance().TOTAL_ANGLE, self.animationFactoryInitializationVisitor.dx, self.animationFactoryInitializationVisitor.dy, self.animationBehaviorFactory.getOrCreateInstance())
        else:
            return AdjustedImageArrayRotationAnimation.createAnimation(self.imageArray, AngleInfo.getInstance(((int(self.angleIncrement) + 32768) % 65536 - 32768)), AngleFactory.getInstance().TOTAL_ANGLE, self.animationBehaviorFactory.getOrCreateInstance())
    

    def getAngleIncrement(self):
        return self.angleIncrement
    

    @java_hints(scaleProperties="ScaleProperties")
    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        pass
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.animation.VectorAnimation import VectorAnimation
# from org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.image.AnimationFrameToImageUtil import AnimationFrameToImageUtil
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.media.ScaleProperties import ScaleProperties
# from org.allbinary.media.image.ImageToRotationImageArrayUtil import ImageToRotationImageArrayUtil
# from org.allbinary.vector.VectorInfo import VectorInfo


