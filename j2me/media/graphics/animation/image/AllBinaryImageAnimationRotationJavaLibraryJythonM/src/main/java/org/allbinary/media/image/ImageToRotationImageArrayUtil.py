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
# package org.allbinary.media.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageToRotationImageArrayUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ImageToRotationImageArrayUtil.instance
    

    def __init__(self):
        pass
    

    # throws Exception
    @java_hints(image="Image", angleIncrement="int", totalAngle="int")
    def generate(self, image, angleIncrement, totalAngle):
        from ab.org.allbinary.media.image.ImageRotationUtil import ImageRotationUtil
        from ab.javax.microedition.lcdui.Image import Image
        imageRotationUtil = ImageRotationUtil.getInstance()
        totalFrames = java_idiv(totalAngle, angleIncrement)
        imageArray = [None] * (totalFrames)
        imageArray[0] = image
        for index in range(1, totalFrames):
            imageArray[index] = imageRotationUtil.createRotatedImage(image, (_jw if [_jw for _jw in (index * angleIncrement,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        return imageArray
# from javax.microedition.lcdui.Image import Image


def _ImageToRotationImageArrayUtil_instance():
    return ImageToRotationImageArrayUtil()

lazy_static(ImageToRotationImageArrayUtil, "instance", _ImageToRotationImageArrayUtil_instance)

