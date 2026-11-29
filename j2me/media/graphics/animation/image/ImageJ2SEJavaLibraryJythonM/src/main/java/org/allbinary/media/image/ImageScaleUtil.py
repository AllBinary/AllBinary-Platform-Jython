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
    def createImage2(self, imageCache, originalImage, scaleNominatorX, scaleDenominatorX, scaleNominatorY, scaleDenominatorY, cached):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.ImageCache import ImageCache
        return self.createImage3(imageCache, originalImage, scaleNominatorX, scaleDenominatorX, scaleNominatorY, scaleDenominatorY, cached, True)
    

    # throws Exception
    def createImage3(self, imageCache, originalImage, scaleNominatorX, scaleDenominatorX, scaleNominatorY, scaleDenominatorY, cached, mutable):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.ImageCache import ImageCache
        width = originalImage.getWidth()
        height = originalImage.getHeight()
        scaleX = scaleNominatorX / scaleDenominatorX
        scaleY = scaleNominatorY / scaleDenominatorY
        image = None
        if cached:
            image = imageCache.get(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self)), int((float(width) * scaleX)), int((float(height) * scaleY)))
        else:
            image = imageCache.get("createImage", int((float(width) * scaleX)), int((float(height) * scaleY)))
        self.scale(originalImage, image, scaleX, scaleY, True)
        return image
    

    # throws Exception
    def scale2(self, originalImage, originalImageArray, ximageToShowArray, unused, scaleX, scaleY, maxScaleX, maxScaleY):
        from ab.javax.microedition.lcdui.Image import Image
        if maxScaleX * originalImage.getWidth() > originalImageArray[0].getWidth() or maxScaleY * originalImage.getHeight() > originalImageArray[0].getHeight():
            originalImageArray[0] = self.imageCreationUtil.createImage(originalImage.getWidth(), originalImage.getHeight(), maxScaleX, maxScaleY)
        self.scale(originalImage, originalImageArray[0], scaleX, scaleY, False)
    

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

