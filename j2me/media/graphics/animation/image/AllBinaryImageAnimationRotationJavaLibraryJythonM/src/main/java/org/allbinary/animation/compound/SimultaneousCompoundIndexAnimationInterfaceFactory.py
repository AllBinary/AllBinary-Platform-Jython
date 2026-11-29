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


class SimultaneousCompoundIndexAnimationInterfaceFactory(AnimationInterfaceFactoryInterface):

    def _init_fields(self):
        if "basicAnimationInterfaceFactoryInterfaceArray" not in vars(self): self.basicAnimationInterfaceFactoryInterfaceArray = None
        if "animationBehaviorFactory" not in vars(self): self.animationBehaviorFactory = None
    

    def __init__(self, basicAnimationInterfaceFactoryInterfaceArray, animationBehaviorFactory):
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        SimultaneousCompoundIndexAnimationInterfaceFactory._init_fields(self)
        self.basicAnimationInterfaceFactoryInterfaceArray = basicAnimationInterfaceFactoryInterfaceArray
        self.animationBehaviorFactory = animationBehaviorFactory
    

    # throws Exception
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
        size = len(self.basicAnimationInterfaceFactoryInterfaceArray)
        animationInterfaceArray = [None] * (size)
        for index in range(0, size):
            animationInterfaceArray[index] = self.basicAnimationInterfaceFactoryInterfaceArray[index].getInstance(instanceId)
        return self.getOrCreate(animationInterfaceArray)
    

    def getOrCreate(self, animationInterfaceArray):
        from ab.org.allbinary.animation.compound.SimultaneousCompoundIndexAnimation import SimultaneousCompoundIndexAnimation
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
        return SimultaneousCompoundIndexAnimation(animationInterfaceArray, self.animationBehaviorFactory.getOrCreateInstance())
    

    def getBasicAnimationInterfaceFactoryInterfaceArray(self):
        return self.basicAnimationInterfaceFactoryInterfaceArray
    

    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        pass
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.animation.IndexedAnimation import IndexedAnimation
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.media.ScaleProperties import ScaleProperties


