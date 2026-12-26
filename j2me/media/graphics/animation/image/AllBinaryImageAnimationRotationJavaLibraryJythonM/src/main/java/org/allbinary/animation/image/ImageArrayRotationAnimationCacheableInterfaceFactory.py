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
from ab.org.allbinary.logic.util.cache.CacheableInterfaceFactoryInterface import CacheableInterfaceFactoryInterface


class ImageArrayRotationAnimationCacheableInterfaceFactory(CacheableInterfaceFactoryInterface):
    

    # throws Exception
    @java_hints(key="object")
    def getInstance(self, key):
        from ab.org.allbinary.animation.image.ImageArrayRotationAnimationCacheable import ImageArrayRotationAnimationCacheable
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.logic.util.cache.CacheableInterface import CacheableInterface
        return ImageArrayRotationAnimationCacheable(key, AnimationBehavior.getInstance())
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.logic.util.cache.CacheableInterface import CacheableInterface


