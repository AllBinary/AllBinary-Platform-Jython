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
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
from ab.org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface


class NullIndexedAnimationFactory(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AnimationInterfaceFactoryInterface, ProceduralAnimationInterfaceFactoryInterface))
    NULL_INDEXED_ANIMATION_ARRAY = [None] * (0)
    NULL_INDEXED_ANIMATION_FACTORY = None

    def _init_fields(self):
        self.NULL_ANIMATION = NullIndexedAnimationInner()
    

    def __init__(self):
        NullIndexedAnimationFactory._init_fields(self)
    

    @staticmethod
    def getFactoryInstance():
        return NullIndexedAnimationFactory.NULL_INDEXED_ANIMATION_FACTORY
    

    # throws Exception
    @java_hints(instanceId="int")
    def getInstance(self, instanceId):
        return self.NULL_ANIMATION
    

    # throws Exception
    @java_hints(animationInterface="Animation")
    def getInstanceAnimation(self, animationInterface):
        return self.NULL_ANIMATION
    

    @java_hints(scaleProperties="ScaleProperties")
    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        pass
# from org.allbinary.media.ScaleProperties import ScaleProperties
from ab.org.allbinary.animation.NullIndexedAnimationInner import NullIndexedAnimationInner


def _NullIndexedAnimationFactory_NULL_INDEXED_ANIMATION_FACTORY():
    return NullIndexedAnimationFactory()

lazy_static(NullIndexedAnimationFactory, "NULL_INDEXED_ANIMATION_FACTORY", _NullIndexedAnimationFactory_NULL_INDEXED_ANIMATION_FACTORY)

