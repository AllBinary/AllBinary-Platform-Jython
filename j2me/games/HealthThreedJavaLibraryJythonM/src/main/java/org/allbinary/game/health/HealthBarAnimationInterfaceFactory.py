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
# package org.allbinary.game.health

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
from ab.org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface


class HealthBarAnimationInterfaceFactory(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AnimationInterfaceFactoryInterface, ProceduralAnimationInterfaceFactoryInterface))
    

    def __init__(self):
        pass
    

    # throws Exception
    def getInstanceByLocation(self, layerInterface, location):
        from ab.org.allbinary.game.health.HealthBarThreedAnimation import HealthBarThreedAnimation
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return HealthBarThreedAnimation(layerInterface, location)
    

    # throws Exception
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.Animation import Animation
        return None
    

    # throws Exception
    def getInstanceAnimation(self, animationInterface):
        from ab.org.allbinary.animation.Animation import Animation
        return None
    

    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        pass
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.media.ScaleProperties import ScaleProperties


