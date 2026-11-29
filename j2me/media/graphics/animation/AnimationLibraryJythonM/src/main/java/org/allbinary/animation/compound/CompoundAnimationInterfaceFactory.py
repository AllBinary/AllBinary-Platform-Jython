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
# package org.allbinary.animation.compound

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface


class CompoundAnimationInterfaceFactory(AnimationInterfaceFactoryInterface):

    def _init_fields(self):
        if "basicAnimationInterfaceFactoryInterfaceArrayP" not in vars(self): self.basicAnimationInterfaceFactoryInterfaceArrayP = None
        if "animationBehaviorFactory" not in vars(self): self.animationBehaviorFactory = None
    

    def __init__(self, basicAnimationInterfaceFactoryInterfaceArray, animationBehaviorFactory):
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        CompoundAnimationInterfaceFactory._init_fields(self)
        self.basicAnimationInterfaceFactoryInterfaceArrayP = basicAnimationInterfaceFactoryInterfaceArray
        self.animationBehaviorFactory = animationBehaviorFactory
    

    # throws Exception
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.Animation import Animation
        size = len(self.basicAnimationInterfaceFactoryInterfaceArrayP)
        animationInterfaceArray = self.createArray(size)
        for index in range(0, size):
            animationInterfaceArray[index] = self.basicAnimationInterfaceFactoryInterfaceArrayP[index].getInstance(instanceId)
        return self.createAnimation(animationInterfaceArray)
    

    def createArray(self, size):
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        return NullAnimationFactory.getFactoryInstance().EMPTY_ARRAY
    

    def createAnimation(self, animationInterfaceArray):
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        return NullAnimationFactory.getFactoryInstance().getInstance(0)
    

    def getBasicAnimationInterfaceFactoryInterfaceArray(self):
        return self.basicAnimationInterfaceFactoryInterfaceArrayP
    

    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        size = len(self.basicAnimationInterfaceFactoryInterfaceArrayP)
        for index in range(0, size):
            self.basicAnimationInterfaceFactoryInterfaceArrayP[index].setInitialScale(scaleProperties)
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.media.ScaleProperties import ScaleProperties


