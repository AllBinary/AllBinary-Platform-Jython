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
        self.imageUtil = ImageUtil.getInstance()
        self.imageJ2SEUtil = ImageJ2SEUtil.getInstance()
        self.imageCreationUtil = ImageCreationUtil.getInstance()
    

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
        width = originalImage.getWidth()
        height = originalImage.getHeight()
        scaleX = (scaleNominatorX / scaleDenominatorX if scaleDenominatorX else java_fdiv(scaleNominatorX, scaleDenominatorX))
        scaleY = (scaleNominatorY / scaleDenominatorY if scaleDenominatorY else java_fdiv(scaleNominatorY, scaleDenominatorY))
        image = None
        if cached:
            image = imageCache.get(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self)), java_d2i((float(width) * scaleX)), java_d2i((float(height) * scaleY)))
        else:
            image = imageCache.get("createImage", java_d2i((float(width) * scaleX)), java_d2i((float(height) * scaleY)))
        self.scale(originalImage, image, scaleX, scaleY, True)
        return image
    

    # throws Exception
    @java_hints(originalImage="Image", originalImageArray="list[Image]", ximageToShowArray="list[Image]", unused="int", scaleX="float", scaleY="float", maxScaleX="float", maxScaleY="float")
    def scale2(self, originalImage, originalImageArray, ximageToShowArray, unused, scaleX, scaleY, maxScaleX, maxScaleY):
        from ab.javax.microedition.lcdui.Image import Image
        if maxScaleX * originalImage.getWidth() > originalImageArray[0].getWidth() or maxScaleY * originalImage.getHeight() > originalImageArray[0].getHeight():
            originalImageArray[0] = self.imageCreationUtil.createImage(originalImage.getWidth(), originalImage.getHeight(), maxScaleX, maxScaleY)
        self.scale(originalImage, originalImageArray[0], scaleX, scaleY, False)
    

    @java_hints(originalImage="Image", newMaxSizeImage="Image", scaleX="float", scaleY="float", clear="bool")
    def scale(self, originalImage, newMaxSizeImage, scaleX, scaleY, clear):
        from ab.javax.microedition.lcdui.Image import Image
        bufferedImage = self.imageUtil.getBufferedImage(originalImage)
        newBufferedImage = self.imageUtil.getBufferedImage(newMaxSizeImage)
        at = AffineTransform.getScaleInstance(scaleX, scaleY)
        g = newBufferedImage.createGraphics()
        if clear:
            g.setBackground(self.imageJ2SEUtil.TRANSPARENT_COLOR)
            g.clearRect(0, 0, newBufferedImage.getWidth(), newBufferedImage.getHeight())
        g.drawRenderedImage(bufferedImage, at)
        g.dispose()
# from java.awt.Graphics2D import Graphics2D
# from java.awt.geom.AffineTransform import AffineTransform
# from java.awt.image.BufferedImage import BufferedImage
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.image.ImageCache import ImageCache
from ab.org.allbinary.media.image.ImageUtil import ImageUtil
from ab.org.allbinary.media.image.ImageJ2SEUtil import ImageJ2SEUtil
from ab.org.allbinary.media.image.ImageCreationUtil import ImageCreationUtil


def _ImageScaleUtil_instance():
    return ImageScaleUtil()

lazy_static(ImageScaleUtil, "instance", _ImageScaleUtil_instance)

