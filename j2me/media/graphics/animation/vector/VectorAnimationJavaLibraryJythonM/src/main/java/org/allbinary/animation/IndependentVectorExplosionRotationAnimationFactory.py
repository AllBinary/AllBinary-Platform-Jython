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


class IndependentVectorExplosionRotationAnimationFactory(ProceduralAnimationInterfaceFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.framePoints = NullUtil.getInstance().NULL_INT_ARRAY_ARRAY_ARRAY
        if "vectorInfo" not in vars(self): self.vectorInfo = None
        if "basicColor" not in vars(self): self.basicColor = None
        if "vectorAnimationFactoryInterface" not in vars(self): self.vectorAnimationFactoryInterface = None
        self.vectorExplosionGenerator = VectorExplosionGenerator.getInstance()
    

    @java_hints(vectorInfo="VectorInfo", basicColor="BasicColor", vectorAnimationFactoryInterface="VectorAnimationFactoryInterface")
    def __init__(self, vectorInfo, basicColor, vectorAnimationFactoryInterface):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.vector.VectorInfo import VectorInfo
        IndependentVectorExplosionRotationAnimationFactory._init_fields(self)
        self.vectorInfo = vectorInfo
        self.basicColor = basicColor
        self.vectorAnimationFactoryInterface = vectorAnimationFactoryInterface
        self.init()
    

    # throws Exception
    def init(self):
        from ab.org.allbinary.animation.VectorRotationGenerator import VectorRotationGenerator
        self.framePoints = VectorRotationGenerator.getInstance().getInstance(self.vectorInfo)
    

    # throws Exception
    @java_hints(animationInterface="Animation")
    def getInstanceAnimation(self, animationInterface):
        frame = 0
        if animationInterface is not None:
            rotationAnimationInterface = animationInterface
            frame = rotationAnimationInterface.getFrame()
        points = self.vectorExplosionGenerator.getInstance(self.framePoints[frame], 6, self.vectorExplosionGenerator.ROTATION)
        return self.vectorAnimationFactoryInterface.getInstance(points, self.basicColor)
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.vector.VectorInfo import VectorInfo
from ab.org.allbinary.animation.VectorExplosionGenerator import VectorExplosionGenerator


