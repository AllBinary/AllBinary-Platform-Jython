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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageCreationUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ImageCreationUtil.instance
    

    def __init__(self):
        pass
    

    # throws Exception
    def createImageWH(self, width, height):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
        image = GameFeatureImageCacheFactory.getInstance().get(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self)), width, height)
        return image
    

    # throws Exception
    def createImage(self, width, height, maxScaleX, maxScaleY):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
        image = GameFeatureImageCacheFactory.getInstance().get(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self)), int((float(width) * maxScaleX)) + 1, int((float(height) * maxScaleY)) + 1)
        return image
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory


def _ImageCreationUtil_instance():
    return ImageCreationUtil()

lazy_static(ImageCreationUtil, "instance", _ImageCreationUtil_instance)

