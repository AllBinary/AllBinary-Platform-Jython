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


class BaseAnimationInterfaceFactoryInterfaceComposite(AnimationInterfaceFactoryInterface):

    def _init_fields(self):
        if "basicAnimationInterfaceFactoryInterfaceArray" not in vars(self): self.basicAnimationInterfaceFactoryInterfaceArray = None
    

    @java_hints(basicAnimationInterfaceFactoryInterfaceArray="list[BasicAnimationInterfaceFactoryInterface]")
    def __init__(self, basicAnimationInterfaceFactoryInterfaceArray):
        BaseAnimationInterfaceFactoryInterfaceComposite._init_fields(self)
        self.basicAnimationInterfaceFactoryInterfaceArray = basicAnimationInterfaceFactoryInterfaceArray
    

    # throws Exception
    @java_hints(instanceId="int")
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        return NullAnimationFactory.getFactoryInstance().getInstance(0)
    

    def getBasicAnimationInterfaceFactoryInterfaceArray(self):
        return self.basicAnimationInterfaceFactoryInterfaceArray
    

    @java_hints(basicAnimationInterfaceFactoryInterfaceArray="list[BasicAnimationInterfaceFactoryInterface]")
    def setBasicAnimationInterfaceFactoryInterfaceArray(self, basicAnimationInterfaceFactoryInterfaceArray):
        self.basicAnimationInterfaceFactoryInterfaceArray = basicAnimationInterfaceFactoryInterfaceArray
    

    @java_hints(scaleProperties="ScaleProperties")
    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        pass
# from org.allbinary.media.ScaleProperties import ScaleProperties


