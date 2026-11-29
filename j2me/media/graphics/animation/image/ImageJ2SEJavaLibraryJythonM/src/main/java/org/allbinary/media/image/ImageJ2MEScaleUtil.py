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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageJ2MEScaleUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ImageJ2MEScaleUtil.instance
    

    def __init__(self):
        pass
    

    # throws Exception
    def scaleArray(self, images, width, height):
        from ab.javax.microedition.lcdui.Image import Image
        scaledImages = [None] * (len(images))
        index = len(images)
        while True:
            index = index - 1
            if not (index >= 0): break
            scaledImages[index] = self.scale(images[index], width, height)
        return scaledImages
    

    # throws Exception
    def scale(self, image, width, height):
        from ab.javax.microedition.lcdui.Image import Image
        sourceWidth = image.getWidth()
        sourceHeight = image.getHeight()
        originalData = [0] * (image.getWidth() * image.getHeight())
        image.getRGB(originalData, 0, image.getWidth(), 0, 0, image.getWidth(), image.getHeight())
        scaledData = [0] * (width * height)
        heightRatioFactor = int((8 * sourceHeight) / height)
        widthRatioFactor = int((8 * sourceWidth) / width)
        scaledIndex = len(scaledData) - 1
        dx = 0
        dy = 0
        index = height
        while True:
            index = index - 1
            if not (index >= 0): break
            dy = int((index * heightRatioFactor)) >> (int(3) & 31)
            index2 = width
            while True:
                index2 = index2 - 1
                if not (index2 >= 0): break
                dx = int((index2 * widthRatioFactor)) >> (int(3) & 31)
                scaledIndex = scaledIndex - 1
                scaledData[(scaledIndex + 1)] = originalData[(sourceWidth * dy) + dx]
        scaledImage = Image.createRGBImage(scaledData, width, height, True)
        return scaledImage
# from javax.microedition.lcdui.Image import Image


def _ImageJ2MEScaleUtil_instance():
    return ImageJ2MEScaleUtil()

lazy_static(ImageJ2MEScaleUtil, "instance", _ImageJ2MEScaleUtil_instance)

