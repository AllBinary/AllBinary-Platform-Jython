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
    

    @java_hints(bufferedImage="Image", totalAngle="int")
    def getRotatedImage(self, bufferedImage, totalAngle):
        from ab.org.eclipse.swt.graphics.Image import Image
        if not (self.features.isFeature(self.gameFeatureFactory.POST_IMAGE_LOADING_MODIFICATION)):
            self.logUtil.putF(self.NO_COPY, self, self.commonStrings.CONSTRUCTOR)
            return bufferedImage
        return bufferedImage
    

    @java_hints(bufferedImage="Image", newBufferedImage="Image", gc="GC", angle="float")
    def getRotatedImage2(self, bufferedImage, newBufferedImage, gc, angle):
        from ab.org.eclipse.swt.graphics.GC import GC
        from ab.org.eclipse.swt.graphics.Image import Image
        if not (self.features.isFeature(self.gameFeatureFactory.POST_IMAGE_LOADING_MODIFICATION)):
            self.logUtil.putF(self.NO_COPY, self, self.commonStrings.CONSTRUCTOR)
            return bufferedImage
        return bufferedImage
    

    @java_hints(originalSwtImage="Image", newSwtImage="Image", gc="GC", totalAngle="int")
    def rotateImage(self, originalSwtImage, newSwtImage, gc, totalAngle):
        from ab.org.eclipse.swt.graphics.GC import GC
        from ab.org.eclipse.swt.graphics.Image import Image
        return self.getRotatedImage2(originalSwtImage, newSwtImage, gc, float(totalAngle))
    

    @java_hints(bufferedImage="Image", newSwtImage="Image", gc="GC", totalAngle="int")
    def getRotatedImageSWT(self, bufferedImage, newSwtImage, gc, totalAngle):
        from ab.org.eclipse.swt.graphics.GC import GC
        from ab.org.eclipse.swt.graphics.Image import Image
        return self.getRotatedImage2(bufferedImage, newSwtImage, gc, float(totalAngle))
    

    @java_hints(bufferedImage="Image", numberOfFrames="int", totalAngle="int")
    def getRotatedImages(self, bufferedImage, numberOfFrames, totalAngle):
        from ab.org.eclipse.swt.graphics.Image import Image
        bufferedImageArray = [None] * (numberOfFrames)
        angle = 0
        size = len(bufferedImageArray)
        for index in range(0, size):
            angle = (_jw if [_jw for _jw in ((java_idiv(totalAngle, size)) * index,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            bufferedImageArray[index] = self.getRotatedImage(bufferedImage, angle)
        return bufferedImageArray
    

    @java_hints(bufferedImageArray="list[Image]")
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
        rows = (java_idiv(size, columns))
        if java_irem(size, columns) != 0:
            rows = rows + 1 if rows != 2147483647 else -2147483648
        firstBufferedImage = bufferedImageArray[0]
        imageData = firstBufferedImage.getImageData()
        bufferedImage = self.imageUtil.create((_jw if [_jw for _jw in (imageData.width * columns,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (imageData.height * rows,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        gc = GC(bufferedImage)
        gc.setAntialias(SWT.ON)
        gc.setInterpolation(SWT.HIGH)
        columnIndex = 0
        rowIndex = 0
        nextBufferedImage = None
        for index in range(0, size):
            if java_idiv(index, 9) != 0 and (index % 9 if index >= 0 else -(-index % 9)) == 0:
                rowIndex = rowIndex + 1 if rowIndex != 2147483647 else -2147483648
                columnIndex = 0
            nextBufferedImage = bufferedImageArray[index]
            imageData = nextBufferedImage.getImageData()
            gc.drawImage(bufferedImage, 0, 0, bufferedImage.getBounds().width, bufferedImage.getBounds().height, (_jw if [_jw for _jw in (imageData.width * columnIndex,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (imageData.height * rowIndex,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), imageData.width, imageData.height)
            columnIndex = columnIndex + 1 if columnIndex != 2147483647 else -2147483648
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

