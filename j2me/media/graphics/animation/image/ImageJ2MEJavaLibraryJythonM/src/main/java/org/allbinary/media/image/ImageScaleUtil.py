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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageScaleUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ImageScaleUtil.instance
    

    def __init__(self):
        pass
    

    # throws Exception
    @java_hints(imageCache="ImageCache", originalImage="Image", scaleNominatorX="float", scaleDenominatorX="float", scaleNominatorY="float", scaleDenominatorY="float", cached="bool")
    def createImage2(self, imageCache, originalImage, scaleNominatorX, scaleDenominatorX, scaleNominatorY, scaleDenominatorY, cached):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.ImageCache import ImageCache
        return self.createImage3(imageCache, originalImage, scaleNominatorX, scaleDenominatorX, scaleNominatorY, scaleDenominatorY, cached, True)
    

    # throws Exception
    @java_hints(imageCache="ImageCache", originalImage="Image", scaleNominatorX="float", scaleDenominatorX="float", scaleNominatorY="float", scaleDenominatorY="float", cached="bool", mutable="bool")
    def createImage3(self, imageCache, originalImage, scaleNominatorX, scaleDenominatorX, scaleNominatorY, scaleDenominatorY, cached, mutable):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.ImageCache import ImageCache
        return originalImage
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.image.ImageCache import ImageCache


def _ImageScaleUtil_instance():
    return ImageScaleUtil()

lazy_static(ImageScaleUtil, "instance", _ImageScaleUtil_instance)

