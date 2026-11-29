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
# package org.allbinary.animation.special

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
from ab.org.allbinary.animation.special.SpecialAnimationInterface import SpecialAnimationInterface


@java_inherited_overloads
class SpecialAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(IndexedAnimation, SpecialAnimationInterface))
    NULL_SPECIAL_ANIMATION = None
    

    @staticmethod
    def getInstance():
        return SpecialAnimation.NULL_SPECIAL_ANIMATION
    

    def __init__(self, animationBehavior):
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        super(SpecialAnimation, self).__init__(animationBehavior)
    

    def nextFrame(self):
        from ab.org.allbinary.animation.IndexedAnimationBehavior import IndexedAnimationBehavior
        indexedAnimationBehavior = (self.animationBehaviorP)
        indexedAnimationBehavior.loopIndex += 1
    

    def setLastFrame(self):
        pass
    

    def isComplete(self):
        return False
    

    def open(self):
        pass
    

    def close(self):
        pass
    

    def process(self):
        pass
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.animation.IndexedAnimationBehavior import IndexedAnimationBehavior


def _SpecialAnimation_NULL_SPECIAL_ANIMATION():
    from ab.org.allbinary.animation.IndexedAnimationBehavior import IndexedAnimationBehavior
    return SpecialAnimation(IndexedAnimationBehavior(1, 250))

lazy_static(SpecialAnimation, "NULL_SPECIAL_ANIMATION", _SpecialAnimation_NULL_SPECIAL_ANIMATION)

