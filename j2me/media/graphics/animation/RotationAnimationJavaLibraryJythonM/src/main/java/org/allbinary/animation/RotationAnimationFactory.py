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
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
from ab.org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface


class RotationAnimationFactory(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AnimationInterfaceFactoryInterface, ProceduralAnimationInterfaceFactoryInterface))

    def _init_fields(self):
        if "totalAngle" not in vars(self): self.totalAngle = 0
        if "angleIncrement" not in vars(self): self.angleIncrement = 0
    

    @staticmethod
    def createFactory():
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        totalAngle = AngleFactory.getInstance().TOTAL_ANGLE
        return RotationAnimationFactory(totalAngle, ((int((java_divide(totalAngle, GameConfigurationCentral.getInstance().getGameControlFidelity()))) + 32768) % 65536 - 32768))
    

    def __init__(self, totalAngle, angleIncrement):
        RotationAnimationFactory._init_fields(self)
        self.totalAngle = totalAngle
        self.angleIncrement = angleIncrement
    

    # throws Exception
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.NullRotationAnimation import NullRotationAnimation
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        return NullRotationAnimation.createTotalAngle(AngleInfo.getInstance(self.angleIncrement), self.totalAngle, AnimationBehavior.getInstance())
    

    # throws Exception
    def getInstanceAnimation(self, animationInterface):
        from ab.org.allbinary.animation.NullRotationAnimation import NullRotationAnimation
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        return NullRotationAnimation.createTotalAngle(AngleInfo.getInstance(self.angleIncrement), self.totalAngle, AnimationBehavior.getInstance())
    

    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        pass
# from org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.media.ScaleProperties import ScaleProperties


