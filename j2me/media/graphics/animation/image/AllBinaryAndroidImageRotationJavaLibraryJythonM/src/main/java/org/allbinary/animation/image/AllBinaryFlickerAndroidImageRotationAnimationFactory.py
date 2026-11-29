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

from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface


class AllBinaryFlickerAndroidImageRotationAnimationFactory(AnimationInterfaceFactoryInterface):

    def _init_fields(self):
        from ab.javax.microedition.lcdui.NullImage import NullImage
        self.image = NullImage.NULL_IMAGE
        if "angleIncrement" not in vars(self): self.angleIncrement = 0
        if "animationBehaviorFactory" not in vars(self): self.animationBehaviorFactory = None
    

    def __init__(self, image, width, height, angleIncrement, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        AllBinaryFlickerAndroidImageRotationAnimationFactory._init_fields(self)
        self.setImage(image)
        self.angleIncrement = angleIncrement
        self.animationBehaviorFactory = animationBehaviorFactory
    

    # throws Exception
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.image.AllBinaryFlickerAndroidImageRotationAnimation import AllBinaryFlickerAndroidImageRotationAnimation
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.media.image.ImageCopyUtil import ImageCopyUtil
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        image = ImageCopyUtil.getInstance().createImage(self.getImage())
        return AllBinaryFlickerAndroidImageRotationAnimation(self.getImage(), image, AngleInfo.getInstance(self.angleIncrement), AngleFactory.getInstance().TOTAL_ANGLE, self.animationBehaviorFactory.getOrCreateInstance())
    

    def getAngleIncrement(self):
        return self.angleIncrement
    

    def setImage(self, image):
        from ab.javax.microedition.lcdui.Image import Image
        self.image = image
    

    def getImage(self):
        from ab.javax.microedition.lcdui.Image import Image
        return self.image
    

    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        pass
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.media.image.ImageCopyUtil import ImageCopyUtil
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.media.ScaleProperties import ScaleProperties


