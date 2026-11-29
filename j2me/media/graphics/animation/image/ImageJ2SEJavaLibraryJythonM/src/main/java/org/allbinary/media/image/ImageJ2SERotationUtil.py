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

import math
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageJ2SERotationUtil(object):
    instance = None

    def _init_fields(self):
        self.imageUtil = ImageUtil.getInstance()
        self.imageJ2SEUtil = ImageJ2SEUtil.getInstance()
        self.TWO_PIE = 2 * math.pi
    

    @staticmethod
    def getInstance():
        return ImageJ2SERotationUtil.instance
    

    def __init__(self):
        ImageJ2SERotationUtil._init_fields(self)
    

    def getRotatedImage(self, bufferedImage, totalAngle):
        return self.getRotatedImageRadians(bufferedImage, self.TWO_PIE * float(totalAngle) / 360.0)
    

    def getRotatedImageRadians(self, bufferedImage, radians):
        newBufferedImage = self.imageUtil.create(bufferedImage.getWidth(None), bufferedImage.getHeight(None))
        return self.drawRotatedImageRadians(bufferedImage, newBufferedImage, newBufferedImage.createGraphics(), radians)
    

    def drawRotatedImageRadians(self, bufferedImage, newBufferedImage, g, radians):
        g.rotate(radians, java_divide(newBufferedImage.getWidth(None), 2), java_divide(newBufferedImage.getHeight(None), 2))
        g.drawImage(bufferedImage, 0, 0, bufferedImage.getWidth(None), bufferedImage.getHeight(None), None)
        g.dispose()
        return newBufferedImage
    

    def rotateImage(self, bufferedImage, newBufferedImage, totalAngle):
        g = newBufferedImage.createGraphics()
        g.setBackground(self.imageJ2SEUtil.TRANSPARENT_COLOR)
        g.clearRect(0, 0, newBufferedImage.getWidth(), newBufferedImage.getHeight())
        return self.drawRotatedImageRadians(bufferedImage, newBufferedImage, g, self.TWO_PIE * float(totalAngle) / 360.0)
    

    def createRotatedImage(self, bufferedImage, newBufferedImage, totalAngle):
        g = newBufferedImage.createGraphics()
        return self.drawRotatedImageRadians(bufferedImage, newBufferedImage, g, self.TWO_PIE * float(totalAngle) / 360.0)
    

    def getRotatedImages(self, bufferedImage, numberOfFrames, totalAngle):
        bufferedImageArray = [None] * (numberOfFrames)
        arc = (self.TWO_PIE) * float(totalAngle) / 360.0
        size = len(bufferedImageArray)
        for index in range(0, size):
            radians = (arc / float(size)) * float(index)
            bufferedImageArray[index] = self.getRotatedImageRadians(bufferedImage, radians)
        return bufferedImageArray
    

    def createSpriteImage(self, bufferedImageArray):
        columns = 9
        rows = 0
        size = len(bufferedImageArray)
        if size < columns:
            columns = size
        rows = (int(size / columns))
        if size % columns != 0:
            rows += 1
        firstBufferedImage = bufferedImageArray[0]
        bufferedImage = self.imageUtil.create(firstBufferedImage.getWidth(None) * columns, firstBufferedImage.getHeight(None) * rows)
        g = bufferedImage.createGraphics()
        columnIndex = 0
        rowIndex = 0
        nextBufferedImage = None
        for index in range(0, size):
            if int(index / 9) != 0 and index % 9 == 0:
                rowIndex += 1
                columnIndex = 0
            nextBufferedImage = bufferedImageArray[index]
            g.drawImage(nextBufferedImage, nextBufferedImage.getWidth(None) * columnIndex, nextBufferedImage.getHeight(None) * rowIndex, nextBufferedImage.getWidth(None), nextBufferedImage.getHeight(None), None)
            columnIndex += 1
        g.dispose()
        return bufferedImage
# from java.awt.Graphics2D import Graphics2D
# from java.awt.Image import Image
# from java.awt.image.BufferedImage import BufferedImage
from ab.org.allbinary.media.image.ImageUtil import ImageUtil
from ab.org.allbinary.media.image.ImageJ2SEUtil import ImageJ2SEUtil


def _ImageJ2SERotationUtil_instance():
    return ImageJ2SERotationUtil()

lazy_static(ImageJ2SERotationUtil, "instance", _ImageJ2SERotationUtil_instance)

