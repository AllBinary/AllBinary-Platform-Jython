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

from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
from ab.org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface


class SingletonAnimationInterfaceFactory(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AnimationInterfaceFactoryInterface, ProceduralAnimationInterfaceFactoryInterface))

    def _init_fields(self):
        if "animationInterface" not in vars(self): self.animationInterface = None
    

    def __init__(self, animationInterface):
        SingletonAnimationInterfaceFactory._init_fields(self)
        self.animationInterface = animationInterface
    

    # throws Exception
    def getInstance(self, instanceId):
        return self.animationInterface
    

    # throws Exception
    def getInstanceAnimation(self, animationInterface):
        return self.animationInterface
    

    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        pass
# from org.allbinary.media.ScaleProperties import ScaleProperties


