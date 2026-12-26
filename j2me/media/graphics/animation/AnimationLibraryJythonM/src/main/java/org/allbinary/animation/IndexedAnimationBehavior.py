# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior


@java_inherited_overloads
class IndexedAnimationBehavior(AnimationBehavior):
    def _java_defaults(self):
        vars(self).setdefault("frameDelayTime", 0)
        vars(self).setdefault("loopTotal", 0)
        vars(self).setdefault("elapsedTime", 0)
        vars(self).setdefault("loopIndex", 0)

    def _init_fields(self):
        if "frameDelayTime" not in vars(self): self.frameDelayTime = 0
        if "loopTotal" not in vars(self): self.loopTotal = 0
        if "elapsedTime" not in vars(self): self.elapsedTime = 0
        if "loopIndex" not in vars(self): self.loopIndex = 0
    

    @java_hints(loopTotal="int", frameDelayTime="long")
    def __init__(self, loopTotal, frameDelayTime):
        IndexedAnimationBehavior._java_defaults(self)
        super(IndexedAnimationBehavior, self).__init__()
        IndexedAnimationBehavior._init_fields(self)
        self.loopTotal = loopTotal
        self.frameDelayTime = frameDelayTime
    

    def reset(self):
        self.loopIndex = 0


