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


class ImageSwtRotationUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.imageUtil = ImageUtil.getInstance()
        self.gameFeatureFactory = GameFeatureFactory.getInstance()
        self.features = Features.getInstance()
        self.NO_COPY = "SWT should not copy images after initial loading as the alpha is not honored"
    

    @staticmethod
    def getInstance():
        return ImageSwtRotationUtil.instance
    

    def __init__(self):
        ImageSwtRotationUtil._init_fields(self)
    

    def getRotatedImage(self, bufferedImage, totalAngle):
        from ab.org.eclipse.swt.graphics.Image import Image
        if not (self.features.isFeature(self.gameFeatureFactory.POST_IMAGE_LOADING_MODIFICATION)):
            self.logUtil.putF(self.NO_COPY, self, self.commonStrings.CONSTRUCTOR)
            return bufferedImage
        return bufferedImage
    

    def getRotatedImage2(self, bufferedImage, newBufferedImage, gc, angle):
        from ab.org.eclipse.swt.graphics.GC import GC
        from ab.org.eclipse.swt.graphics.Image import Image
        if not (self.features.isFeature(self.gameFeatureFactory.POST_IMAGE_LOADING_MODIFICATION)):
            self.logUtil.putF(self.NO_COPY, self, self.commonStrings.CONSTRUCTOR)
            return bufferedImage
        return bufferedImage
    

    def rotateImage(self, originalSwtImage, newSwtImage, gc, totalAngle):
        from ab.org.eclipse.swt.graphics.GC import GC
        from ab.org.eclipse.swt.graphics.Image import Image
        return self.getRotatedImage2(originalSwtImage, newSwtImage, gc, totalAngle)
    

    def getRotatedImageSWT(self, bufferedImage, newSwtImage, gc, totalAngle):
        from ab.org.eclipse.swt.graphics.GC import GC
        from ab.org.eclipse.swt.graphics.Image import Image
        return self.getRotatedImage2(bufferedImage, newSwtImage, gc, totalAngle)
    

    def getRotatedImages(self, bufferedImage, numberOfFrames, totalAngle):
        from ab.org.eclipse.swt.graphics.Image import Image
        bufferedImageArray = [None] * (numberOfFrames)
        angle = 0
        size = len(bufferedImageArray)
        for index in range(0, size):
            angle = (int(totalAngle / size)) * index
            bufferedImageArray[index] = self.getRotatedImage(bufferedImage, angle)
        return bufferedImageArray
    

    def createSpriteImage(self, bufferedImageArray):
        from ab.org.eclipse.swt.SWT import SWT
        from ab.org.eclipse.swt.graphics.GC import GC
        from ab.org.eclipse.swt.graphics.ImageData import ImageData
        from ab.org.eclipse.swt.graphics.Image import Image
        columns = 9
        rows = 0
        size = len(bufferedImageArray)
        if size < columns:
            columns = size
        rows = (int(size / columns))
        if size % columns != 0:
            rows += 1
        firstBufferedImage = bufferedImageArray[0]
        imageData = firstBufferedImage.getImageData()
        bufferedImage = self.imageUtil.create(imageData.width * columns, imageData.height * rows)
        gc = GC(bufferedImage)
        gc.setAntialias(SWT.ON)
        gc.setInterpolation(SWT.HIGH)
        columnIndex = 0
        rowIndex = 0
        nextBufferedImage = None
        for index in range(0, size):
            if int(index / 9) != 0 and index % 9 == 0:
                rowIndex += 1
                columnIndex = 0
            nextBufferedImage = bufferedImageArray[index]
            imageData = nextBufferedImage.getImageData()
            gc.drawImage(bufferedImage, 0, 0, bufferedImage.getBounds().width, bufferedImage.getBounds().height, imageData.width * columnIndex, imageData.height * rowIndex, imageData.width, imageData.height)
            columnIndex += 1
        gc.dispose()
        return bufferedImage
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.eclipse.swt.SWT import SWT
# from org.eclipse.swt.graphics.GC import GC
# from org.eclipse.swt.graphics.ImageData import ImageData
# from org.eclipse.swt.graphics.Image import Image
from ab.org.allbinary.media.image.ImageUtil import ImageUtil


def _ImageSwtRotationUtil_instance():
    return ImageSwtRotationUtil()

lazy_static(ImageSwtRotationUtil, "instance", _ImageSwtRotationUtil_instance)

