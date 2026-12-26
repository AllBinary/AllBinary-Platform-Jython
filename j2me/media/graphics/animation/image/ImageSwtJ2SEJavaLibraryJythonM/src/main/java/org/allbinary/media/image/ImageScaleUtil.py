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


class ImageScaleUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.imageCopyUtil = ImageCopyUtil.getInstance()
        self.gameFeatureFactory = GameFeatureFactory.getInstance()
        self.features = Features.getInstance()
        self.NO_COPY = "SWT should not copy images after initial loading as the alpha is not honored"
    

    @staticmethod
    def getInstance():
        return ImageScaleUtil.instance
    

    def __init__(self):
        ImageScaleUtil._init_fields(self)
    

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
        if not (self.features.isFeature(self.gameFeatureFactory.POST_IMAGE_LOADING_MODIFICATION)):
            self.logUtil.putF(self.NO_COPY, self, self.commonStrings.CONSTRUCTOR)
            return originalImage
        width = originalImage.getWidth()
        height = originalImage.getHeight()
        scaleX = (scaleNominatorX / scaleDenominatorX if scaleDenominatorX else java_fdiv(scaleNominatorX, scaleDenominatorX))
        scaleY = (scaleNominatorY / scaleDenominatorY if scaleDenominatorY else java_fdiv(scaleNominatorY, scaleDenominatorY))
        scaledImage = self.imageCopyUtil.createImageWH(originalImage, java_d2i((scaleX * float(width))), java_d2i((scaleY * float(height))), mutable)
        return scaledImage
    

    # throws Exception
    @java_hints(originalImage="Image", originalImageArray="list[Image]", ximageToShowArray="list[Image]", unused="int", scaleX="float", scaleY="float", maxScaleX="float", maxScaleY="float")
    def scale2(self, originalImage, originalImageArray, ximageToShowArray, unused, scaleX, scaleY, maxScaleX, maxScaleY):
        from ab.javax.microedition.lcdui.Image import Image
        self.scale(originalImage, originalImageArray, ximageToShowArray, unused, scaleX, scaleY, maxScaleX, maxScaleY, True)
    

    # throws Exception
    @java_hints(originalImage="Image", originalImageArray="list[Image]", ximageToShowArray="list[Image]", unused="int", scaleX="float", scaleY="float", maxScaleX="float", maxScaleY="float", mutable="bool")
    def scale(self, originalImage, originalImageArray, ximageToShowArray, unused, scaleX, scaleY, maxScaleX, maxScaleY, mutable):
        from ab.javax.microedition.lcdui.Image import Image
        width = originalImage.getWidth()
        height = originalImage.getHeight()
        scaledImage = self.imageCopyUtil.createImageWH(originalImage, java_d2i((scaleX * float(width))), java_d2i((scaleY * float(height))), mutable)
        originalImageArray[0] = scaledImage
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
# from org.allbinary.image.ImageCache import ImageCache
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.media.image.ImageCopyUtil import ImageCopyUtil


def _ImageScaleUtil_instance():
    return ImageScaleUtil()

lazy_static(ImageScaleUtil, "instance", _ImageScaleUtil_instance)

