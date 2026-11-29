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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageToRotationImageArrayUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ImageToRotationImageArrayUtil.instance
    

    def __init__(self):
        pass
    

    # throws Exception
    def generate(self, image, angleIncrement, totalAngle):
        from ab.org.allbinary.media.image.ImageRotationUtil import ImageRotationUtil
        from ab.javax.microedition.lcdui.Image import Image
        imageRotationUtil = ImageRotationUtil.getInstance()
        totalFrames = int(totalAngle / angleIncrement)
        imageArray = [None] * (totalFrames)
        imageArray[0] = image
        for index in range(1, totalFrames):
            imageArray[index] = imageRotationUtil.createRotatedImage(image, index * angleIncrement)
        return imageArray
# from javax.microedition.lcdui.Image import Image


def _ImageToRotationImageArrayUtil_instance():
    return ImageToRotationImageArrayUtil()

lazy_static(ImageToRotationImageArrayUtil, "instance", _ImageToRotationImageArrayUtil_instance)

