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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface


class VectorRotationAnimationInterfaceFactory(AnimationInterfaceFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.currentPoints = NullUtil.getInstance().NULL_INT_ARRAY_ARRAY_ARRAY
        self.basicColor = BasicColorFactory.getInstance().WHITE
        if "animationBehaviorFactory" not in vars(self): self.animationBehaviorFactory = None
    

    @java_hints(currentPoints="list[list[list[int]]]", basicColor="BasicColor", animationBehaviorFactory="AnimationBehaviorFactory")
    def __init__(self, currentPoints, basicColor, animationBehaviorFactory):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        VectorRotationAnimationInterfaceFactory._init_fields(self)
        self.currentPoints = currentPoints
        self.setBasicColorP(basicColor)
        self.animationBehaviorFactory = animationBehaviorFactory
    

    # throws Exception
    @java_hints(instanceId="int")
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.VectorRotationAnimation import VectorRotationAnimation
        return VectorRotationAnimation(self.currentPoints, self.getBasicColorP(), self.animationBehaviorFactory.getOrCreateInstance())
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.basicColor = basicColor
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.basicColor
    

    @java_hints(scaleProperties="ScaleProperties")
    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        pass
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.media.ScaleProperties import ScaleProperties


