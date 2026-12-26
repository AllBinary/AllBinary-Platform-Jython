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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface


#TWB - Adjustments should be done in the resource creation and not at the animation level
class PooledImageArrayRotationAnimationFactory(AnimationInterfaceFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.allBinaryImageRotationAnimationInfo = NullUtil.getInstance().NULL_OBJECT
        if "animationBehaviorFactory" not in vars(self): self.animationBehaviorFactory = None
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", animationBehaviorFactory="AnimationBehaviorFactory")
    def createFactory(image, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        totalAngle = AngleFactory.getInstance().TOTAL_ANGLE
        angleIncrement = (java_divide(totalAngle, GameConfigurationCentral.getInstance().getGameControlFidelity()))
        return PooledImageArrayRotationAnimationFactory(image, image.getWidth(), image.getHeight(), -image.getWidth() >> 2, -image.getHeight() >> 2, angleIncrement, animationBehaviorFactory)
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", dx="int", dy="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def createDXY(image, dx, dy, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        totalAngle = AngleFactory.getInstance().TOTAL_ANGLE
        angleIncrement = (java_divide(totalAngle, GameConfigurationCentral.getInstance().getGameControlFidelity()))
        return PooledImageArrayRotationAnimationFactory(image, image.getWidth(), image.getHeight(), dx, dy, angleIncrement, animationBehaviorFactory)
    

    @java_hints(image="Image", width="int", height="int", dx="int", dy="int", angleIncrement="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def __init__(self, image, width, height, dx, dy, angleIncrement, animationBehaviorFactory):
        from ab.org.allbinary.animation.image.ImageArrayRotationAnimationInfo import ImageArrayRotationAnimationInfo
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.media.image.ImageToRotationImageArrayUtil import ImageToRotationImageArrayUtil
        PooledImageArrayRotationAnimationFactory._init_fields(self)
        self.animationBehaviorFactory = animationBehaviorFactory
        totalAngle = AngleFactory.getInstance().TOTAL_ANGLE
        imageArray = ImageToRotationImageArrayUtil.getInstance().generate(image, angleIncrement, totalAngle)
        self.allBinaryImageRotationAnimationInfo = ImageArrayRotationAnimationInfo(imageArray, angleIncrement, totalAngle, dx, dy)
    

    # throws Exception
    @java_hints(instanceId="int")
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.image.AdjustedImageArrayRotationAnimation import AdjustedImageArrayRotationAnimation
        from ab.org.allbinary.animation.Animation import Animation
        return AdjustedImageArrayRotationAnimation.createAdjustedImageArrayRotationAnimationInfo(self.allBinaryImageRotationAnimationInfo, self.animationBehaviorFactory.getOrCreateInstance())
    

    @java_hints(scaleProperties="ScaleProperties")
    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        pass
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.media.ScaleProperties import ScaleProperties
# from org.allbinary.media.image.ImageToRotationImageArrayUtil import ImageToRotationImageArrayUtil


