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
# package org.allbinary.animation.vector

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface


class LineAnimationFactory(AnimationInterfaceFactoryInterface):

    def _init_fields(self):
        if "basicColor" not in vars(self): self.basicColor = None
    

    @java_hints(basicColor="BasicColor")
    def __init__(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        LineAnimationFactory._init_fields(self)
        self.basicColor = basicColor
    

    # throws Exception
    @java_hints(instanceId="int")
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.vector.LineAnimation import LineAnimation
        from ab.org.allbinary.animation.Animation import Animation
        return LineAnimation(self.basicColor)
    

    @java_hints(scaleProperties="ScaleProperties")
    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        pass
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.media.ScaleProperties import ScaleProperties


