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
# package org.allbinary.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class IndexedAnimationToImageArrayUtil(object):
    

    # throws Exception
    @staticmethod
    @java_hints(width="int", height="int", sequentialAnimationInterface="IndexedAnimation")
    def getInstance(width, height, sequentialAnimationInterface):
        from ab.org.allbinary.image.AnimationFrameToImageUtil import AnimationFrameToImageUtil
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
        size = sequentialAnimationInterface.getAnimationSize()
        imageArray = [None] * (size)
        for index in range(0, size):
            sequentialAnimationInterface.setFrame(index)
            imageArray[index] = AnimationFrameToImageUtil.getInstance().getInstanceWH(width, height, sequentialAnimationInterface)
        return imageArray
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.IndexedAnimation import IndexedAnimation


