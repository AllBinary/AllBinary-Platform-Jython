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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.animation.compound.CompoundAnimationInterfaceFactory import CompoundAnimationInterfaceFactory


@java_inherited_overloads
class AutoCompoundRotationAnimationInterfaceFactory(CompoundAnimationInterfaceFactory):
    

    def __init__(self, basicAnimationInterfaceFactoryInterfaceArray, animationBehaviorFactory):
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
        super(AutoCompoundRotationAnimationInterfaceFactory, self).__init__(basicAnimationInterfaceFactoryInterfaceArray, animationBehaviorFactory)
    

    def createArray(self, size):
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.RotationAnimation import RotationAnimation
        return [None] * (size)
    

    def createAnimation(self, animationInterfaceArray):
        from ab.org.allbinary.animation.compound.AutoCompoundRotationAnimation import AutoCompoundRotationAnimation
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.RotationAnimation import RotationAnimation
        return AutoCompoundRotationAnimation(animationInterfaceArray, self.animationBehaviorFactory.getOrCreateInstance())
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
# from org.allbinary.animation.RotationAnimation import RotationAnimation


