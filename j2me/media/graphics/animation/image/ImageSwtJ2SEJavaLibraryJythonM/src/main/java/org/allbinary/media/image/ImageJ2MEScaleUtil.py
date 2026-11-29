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
        from ab.org.allbinary.media.image.ImageCopyUtil import ImageCopyUtil
        from ab.javax.microedition.lcdui.Image import Image
        scaledImage = ImageCopyUtil.getInstance().createImageWH(image, width, height, True)
        return scaledImage
# from javax.microedition.lcdui.Image import Image


def _ImageJ2MEScaleUtil_instance():
    return ImageJ2MEScaleUtil()

lazy_static(ImageJ2MEScaleUtil, "instance", _ImageJ2MEScaleUtil_instance)

