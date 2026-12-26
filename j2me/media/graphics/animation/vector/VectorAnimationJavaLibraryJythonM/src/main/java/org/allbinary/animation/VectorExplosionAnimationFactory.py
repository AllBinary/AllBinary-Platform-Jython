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
from ab.org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface


class VectorExplosionAnimationFactory(ProceduralAnimationInterfaceFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        self.vectorExplosionGenerator = VectorExplosionGenerator.getInstance()
        self.basicColor = BasicColorFactory.getInstance().WHITE
        if "animationBehaviorFactory" not in vars(self): self.animationBehaviorFactory = None
    

    @java_hints(basicColor="BasicColor", animationBehaviorFactory="AnimationBehaviorFactory")
    def __init__(self, basicColor, animationBehaviorFactory):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        VectorExplosionAnimationFactory._init_fields(self)
        self.animationBehaviorFactory = animationBehaviorFactory
        self.setBasicColorP(basicColor)
    

    # throws Exception
    @java_hints(animationInterface="Animation")
    def getInstanceAnimation(self, animationInterface):
        from ab.org.allbinary.animation.VectorRotationAnimation import VectorRotationAnimation
        vectorRotationAnimationInterface = animationInterface
        frame = vectorRotationAnimationInterface.getFrame()
        framePoints = vectorRotationAnimationInterface.getPoints(frame)
        points = self.vectorExplosionGenerator.getInstance(framePoints, 6, self.vectorExplosionGenerator.ROTATION)
        return VectorRotationAnimation(points, self.getBasicColorP(), self.animationBehaviorFactory.getOrCreateInstance())
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.basicColor = basicColor
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.basicColor
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
from ab.org.allbinary.animation.VectorExplosionGenerator import VectorExplosionGenerator


