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
# package org.allbinary.media.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageJ2MEScaleUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ImageJ2MEScaleUtil.instance
    

    def __init__(self):
        pass
    

    # throws Exception
    @java_hints(images="list[Image]", width="int", height="int")
    def scaleArray(self, images, width, height):
        from ab.javax.microedition.lcdui.Image import Image
        scaledImages = [None] * (len(images))
        index = len(images)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            scaledImages[index] = self.scale(images[index], width, height)
        return scaledImages
    

    # throws Exception
    @java_hints(image="Image", width="int", height="int")
    def scale(self, image, width, height):
        from ab.org.allbinary.media.image.ImageCopyUtil import ImageCopyUtil
        from ab.javax.microedition.lcdui.Image import Image
        scaledImage = ImageCopyUtil.getInstance().createImageWH(image, width, height, True)
        return scaledImage
# from javax.microedition.lcdui.Image import Image


def _ImageJ2MEScaleUtil_instance():
    return ImageJ2MEScaleUtil()

lazy_static(ImageJ2MEScaleUtil, "instance", _ImageJ2MEScaleUtil_instance)

