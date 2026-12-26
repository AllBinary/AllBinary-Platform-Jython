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
# package org.allbinary.animation.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface


class ImageArrayAnimationFactory(AnimationInterfaceFactoryInterface):

    def _init_fields(self):
        self.dx = 0
        self.dy = 0
        if "imageArray" not in vars(self): self.imageArray = None
        if "animationBehaviorFactory" not in vars(self): self.animationBehaviorFactory = None
    

    @java_hints(imageArray="list[Image]", dx="int", dy="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def __init__(self, imageArray, dx, dy, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        ImageArrayAnimationFactory._init_fields(self)
        self.imageArray = imageArray
        self.animationBehaviorFactory = animationBehaviorFactory
        self.dx = dx
        self.dy = dy
    

    # throws Exception
    @java_hints(instanceId="int")
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.image.ImageArrayAnimation import ImageArrayAnimation
        from ab.org.allbinary.animation.image.AdjustedImageArrayAnimation import AdjustedImageArrayAnimation
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        if self.dx != 0 or self.dy != 0:
            return AdjustedImageArrayAnimation(self.imageArray, self.dx, self.dy, self.animationBehaviorFactory.getOrCreateInstance())
        else:
            return ImageArrayAnimation(self.imageArray, AnimationBehavior.getInstance())
    

    @java_hints(scaleProperties="ScaleProperties")
    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        pass
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.media.ScaleProperties import ScaleProperties


