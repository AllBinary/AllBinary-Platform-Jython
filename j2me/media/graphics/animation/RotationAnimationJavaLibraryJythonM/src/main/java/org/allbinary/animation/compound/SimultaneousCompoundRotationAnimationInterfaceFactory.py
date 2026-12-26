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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.compound.CompoundAnimationInterfaceFactory import CompoundAnimationInterfaceFactory


@java_inherited_overloads
class SimultaneousCompoundRotationAnimationInterfaceFactory(CompoundAnimationInterfaceFactory):
    

    @java_hints(basicAnimationInterfaceFactoryInterfaceArray="list[AnimationInterfaceFactoryInterface]", animationBehaviorFactory="AnimationBehaviorFactory")
    def __init__(self, basicAnimationInterfaceFactoryInterfaceArray, animationBehaviorFactory):
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        super(SimultaneousCompoundRotationAnimationInterfaceFactory, self).__init__(basicAnimationInterfaceFactoryInterfaceArray, animationBehaviorFactory)
        if animationBehaviorFactory is AnimationBehaviorFactory.getInstance():
            ForcedLogUtil.log("Using default AnimationBehaviorFactory with IndexedAnimationFactory", self)
    

    @java_hints(size="int")
    def createArray(self, size):
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.RotationAnimation import RotationAnimation
        return [None] * (size)
    

    @java_hints(animationInterfaceArray="list[Animation]")
    def createAnimation(self, animationInterfaceArray):
        from ab.org.allbinary.animation.compound.SimultaneousCompoundRotationAnimation import SimultaneousCompoundRotationAnimation
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.RotationAnimation import RotationAnimation
        return SimultaneousCompoundRotationAnimation(animationInterfaceArray, self.animationBehaviorFactory.getOrCreateInstance())
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
# from org.allbinary.animation.RotationAnimation import RotationAnimation
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil


