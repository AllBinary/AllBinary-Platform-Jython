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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.VectorAnimation import VectorAnimation


@java_inherited_overloads
class TimedVectorAnimation(VectorAnimation):
    def _java_defaults(self):
        vars(self).setdefault("timeElapsedHelper", None)

    def _init_fields(self):
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.timeElapsedHelper = TimeDelayHelper(200)
    

    @java_hints(currentPoints="list[list[list[int]]]", basicColor="BasicColor", animationBehavior="AnimationBehavior")
    def __init__(self, currentPoints, basicColor, animationBehavior):
        TimedVectorAnimation._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(TimedVectorAnimation, self).__init__(currentPoints, basicColor, animationBehavior)
        TimedVectorAnimation._init_fields(self)
    

    def nextFrame(self):
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        if self.timeElapsedHelper.isTime(GameTickTimeDelayHelperFactory.getInstance().startTime):
            java_super_call(super(TimedVectorAnimation, self), "nextFrame")
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


