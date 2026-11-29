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

from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
from ab.org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface


class NullSpecialAnimationFactory(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AnimationInterfaceFactoryInterface, ProceduralAnimationInterfaceFactoryInterface))
    NULL_SPECIAL_ANIMATION_FACTORY = None
    

    def __init__(self):
        pass
    

    @staticmethod
    def getFactoryInstance():
        return NullSpecialAnimationFactory.NULL_SPECIAL_ANIMATION_FACTORY
    

    # throws Exception
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.special.SpecialAnimation import SpecialAnimation
        return SpecialAnimation.getInstance()
    

    # throws Exception
    def getInstanceAnimation(self, animationInterface):
        from ab.org.allbinary.animation.special.SpecialAnimation import SpecialAnimation
        return SpecialAnimation.getInstance()
    

    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        pass
# from org.allbinary.animation.special.SpecialAnimation import SpecialAnimation
# from org.allbinary.media.ScaleProperties import ScaleProperties


def _NullSpecialAnimationFactory_NULL_SPECIAL_ANIMATION_FACTORY():
    return NullSpecialAnimationFactory()

lazy_static(NullSpecialAnimationFactory, "NULL_SPECIAL_ANIMATION_FACTORY", _NullSpecialAnimationFactory_NULL_SPECIAL_ANIMATION_FACTORY)

