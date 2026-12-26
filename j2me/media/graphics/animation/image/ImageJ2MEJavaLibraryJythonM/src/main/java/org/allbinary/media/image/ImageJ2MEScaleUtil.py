# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2023 AllBinary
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
        from ab.javax.microedition.lcdui.Image import Image
        sourceWidth = image.getWidth()
        sourceHeight = image.getHeight()
        originalData = [0] * (image.getWidth() * image.getHeight())
        image.getRGB(originalData, 0, image.getWidth(), 0, 0, image.getWidth(), image.getHeight())
        scaledData = [0] * (((((width * height) + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        heightRatioFactor = java_idiv(((_jw if [_jw for _jw in (8 * sourceHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)), height)
        widthRatioFactor = java_idiv(((_jw if [_jw for _jw in (8 * sourceWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)), width)
        scaledIndex = (_jw if [_jw for _jw in (len(scaledData) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        dx = 0
        dy = 0
        index = height
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            dy = int(((_jw if [_jw for _jw in (index * heightRatioFactor,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))) >> (int(3) & 31)
            index2 = width
            while [index2 for index2 in (index2 - 1 if index2 > -1073741823 else (index2 - 1 if index2 != -2147483648 else 2147483647),)][0] >= 0:
                dx = int(((_jw if [_jw for _jw in (index2 * widthRatioFactor,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))) >> (int(3) & 31)
                scaledData[([scaledIndex for scaledIndex in (scaledIndex - 1,)][0] + 1 if scaledIndex > -1073741823 else ([scaledIndex for scaledIndex in (scaledIndex - 1,)][0] + 1 if scaledIndex != -2147483648 else [scaledIndex for scaledIndex in (2147483647,)][0] - 4294967295))] = originalData[(sourceWidth * dy) + dx]
        scaledImage = Image.createRGBImage(scaledData, width, height, True)
        return scaledImage
# from javax.microedition.lcdui.Image import Image


def _ImageJ2MEScaleUtil_instance():
    return ImageJ2MEScaleUtil()

lazy_static(ImageJ2MEScaleUtil, "instance", _ImageJ2MEScaleUtil_instance)

