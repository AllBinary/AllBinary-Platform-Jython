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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface


class CompoundAnimationInterfaceFactory(AnimationInterfaceFactoryInterface):

    def _init_fields(self):
        if "basicAnimationInterfaceFactoryInterfaceArrayP" not in vars(self): self.basicAnimationInterfaceFactoryInterfaceArrayP = None
        if "animationBehaviorFactory" not in vars(self): self.animationBehaviorFactory = None
    

    @java_hints(basicAnimationInterfaceFactoryInterfaceArray="list[AnimationInterfaceFactoryInterface]", animationBehaviorFactory="AnimationBehaviorFactory")
    def __init__(self, basicAnimationInterfaceFactoryInterfaceArray, animationBehaviorFactory):
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        CompoundAnimationInterfaceFactory._init_fields(self)
        self.basicAnimationInterfaceFactoryInterfaceArrayP = basicAnimationInterfaceFactoryInterfaceArray
        self.animationBehaviorFactory = animationBehaviorFactory
    

    # throws Exception
    @java_hints(instanceId="int")
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.Animation import Animation
        size = len(self.basicAnimationInterfaceFactoryInterfaceArrayP)
        animationInterfaceArray = self.createArray(size)
        for index in range(0, size):
            animationInterfaceArray[index] = self.basicAnimationInterfaceFactoryInterfaceArrayP[index].getInstance(instanceId)
        return self.createAnimation(animationInterfaceArray)
    

    @java_hints(size="int")
    def createArray(self, size):
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        return NullAnimationFactory.getFactoryInstance().EMPTY_ARRAY
    

    @java_hints(animationInterfaceArray="list[Animation]")
    def createAnimation(self, animationInterfaceArray):
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        return NullAnimationFactory.getFactoryInstance().getInstance(0)
    

    def getBasicAnimationInterfaceFactoryInterfaceArray(self):
        return self.basicAnimationInterfaceFactoryInterfaceArrayP
    

    @java_hints(scaleProperties="ScaleProperties")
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


