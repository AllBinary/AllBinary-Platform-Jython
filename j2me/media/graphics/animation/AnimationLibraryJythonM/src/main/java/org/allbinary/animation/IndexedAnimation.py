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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.Animation import Animation
from ab.org.allbinary.animation.IndexedAnimationInterface import IndexedAnimationInterface


@java_inherited_overloads
class IndexedAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Animation, IndexedAnimationInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("animationBehaviorP", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "animationBehaviorP" not in vars(self): self.animationBehaviorP = None
    

    @java_hints(animationBehavior="AnimationBehavior")
    def __init__(self, animationBehavior):
        IndexedAnimation._java_defaults(self)
        super(IndexedAnimation, self).__init__()
        IndexedAnimation._init_fields(self)
        self.animationBehaviorP = animationBehavior
    

    def getAnimationBehavior(self):
        return self.animationBehaviorP
    

    def reset(self):
        self.animationBehaviorP.reset()
        self.setFrame(0)
    

    @java_hints(index="int")
    def setFrame(self, index):
        pass
    

    def getFrame(self):
        return 0
    

    # throws Exception
    def getAnimationSize(self):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    def getSize(self):
        return 0
    

    def previousFrame(self):
        pass
    

    def isLastFrame(self):
        if self.getFrame() == (_jw if [_jw for _jw in (self.getSize() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            return True
        else:
            return False
    

    @java_hints(sequence="list[int]")
    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
    

    @java_hints(indexedAnimation="IndexedAnimation")
    def setState(self, indexedAnimation):
        self.setFrame(indexedAnimation.getFrame())
        self.setDx(indexedAnimation.getDx())
        self.setDy(indexedAnimation.getDy())
    

    def getWidth(self):
        return 0
    

    def getHeight(self):
        return 0
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.string.CommonStrings import CommonStrings


