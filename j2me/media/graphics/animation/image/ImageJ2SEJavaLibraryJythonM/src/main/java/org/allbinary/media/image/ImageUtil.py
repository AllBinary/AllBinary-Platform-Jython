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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        self.IIOIMAGE_POOL_NAME = "IIOIMAGE_POOL_NAME"
        self.CREATE_BUFFERED_IMAGE = "createBufferedImage"
    

    @staticmethod
    def getInstance():
        return ImageUtil.instance
    

    def __init__(self):
        ImageUtil._init_fields(self)
    

    def getDefaultConfiguration(self):
        ge = GraphicsEnvironment.getLocalGraphicsEnvironment()
        gd = ge.getDefaultScreenDevice()
        return gd.getDefaultConfiguration()
    

    def create(self, width, height):
        graphicsConfiguration = self.getDefaultConfiguration()
        return graphicsConfiguration.createCompatibleImage(width, height, Transparency.TRANSLUCENT)
    

    # throws Exception
    def createBufferedImageForResize(self, bufferedImageArray, percent, scale):
        size = len(bufferedImageArray)
        scaledBufferedImageArray = [None] * (size)
        bufferedImage = None
        for index in range(0, size):
            bufferedImage = bufferedImageArray[index]
            newWidth = int((java_divide(bufferedImage.getWidth() * percent, 100)))
            newHeight = int((java_divide(bufferedImage.getHeight() * percent, 100)))
            scaledBufferedImageArray[index] = self.createBufferedImage(bufferedImage, newWidth, newHeight, scale)
        return scaledBufferedImageArray
    

    # throws Exception
    def createBufferedImage2(self, bufferedImageArray, percent, scale):
        size = len(bufferedImageArray)
        scaledBufferedImageArray = [None] * (size)
        bufferedImage = None
        for index in range(0, size):
            bufferedImage = bufferedImageArray[index]
            newWidth = int((bufferedImage.getWidth() * percent))
            newHeight = int((bufferedImage.getHeight() * percent))
            scaledBufferedImageArray[index] = self.createBufferedImage(bufferedImage, newWidth, newHeight, scale)
        return scaledBufferedImageArray
    

    # throws Exception
    def createBufferedImage3(self, bufferedImageArray, width, height, scale):
        size = len(bufferedImageArray)
        scaledBufferedImageArray = [None] * (size)
        for index in range(0, size):
            scaledBufferedImageArray[index] = self.createBufferedImage(bufferedImageArray[index], width, height, scale)
        return scaledBufferedImageArray
    

    # throws Exception
    def createBufferedImageForSave(self, bufferedImage, newWidth, newHeight):
        return self.createBufferedImage(bufferedImage, newWidth, newHeight, True)
    

    # throws Exception
    def createBufferedImage(self, bufferedImage, newWidth, newHeight, scale):
        return self.createBufferedImageAllowTranslate(bufferedImage, newWidth, newHeight, scale, False)
    

    # throws Exception
    def createBufferedImageAllowTranslate(self, bufferedImage, newWidth, newHeight, scale, allowTranslate):
        width = bufferedImage.getWidth()
        height = bufferedImage.getHeight()
        d_newWidth = float(newWidth)
        d_newHeight = float(newHeight)
        widthRatio = d_newWidth / width
        heightRatio = d_newHeight / height
        ratioX = 1.0
        ratioY = 1.0
        if scale:
            ratioX = widthRatio
            ratioY = heightRatio
        affineTransform = AffineTransform.getScaleInstance(ratioX, ratioY)
        if not (scale) and allowTranslate:
            dx = (float(newWidth) - width) / 2.0
            dy = (float(newHeight) - height) / 2.0
            affineTransform.translate(dx, dy)
        newBufferedImage = BufferedImage(newWidth, newHeight, BufferedImage.TYPE_INT_ARGB_PRE)
        graphics = newBufferedImage.createGraphics()
        graphics.drawRenderedImage(bufferedImage, affineTransform)
        return newBufferedImage
    

    # throws Exception
    def createBufferedImageWithLargerCanvas(self, bufferedImage, newWidth, newHeight):
        width = bufferedImage.getWidth()
        height = bufferedImage.getHeight()
        d_newWidth = float(newWidth)
        d_newHeight = float(newHeight)
        widthRatio = d_newWidth / width
        heightRatio = d_newHeight / height
        dx2 = int((float(newWidth) - width))
        dy2 = int((float(newHeight) - height))
        dx = int(dx2 / 2)
        dy = int(dy2 / 2)
        dx4 = int(dx2 / 4)
        dy4 = int(dy2 / 4)
        newBufferedImage = BufferedImage(newWidth, newHeight, BufferedImage.TYPE_INT_ARGB_PRE)
        graphics = newBufferedImage.createGraphics()
        graphics.drawImage(bufferedImage, dx4, dy4, None)
        return newBufferedImage
    

    def convertToBufferedImage(self, toolkitImage):
        from ab.javax.microedition.lcdui.Image import Image
        if toolkitImage is None:
            return None
        bufferedImage = BufferedImage(toolkitImage.getWidth(None), toolkitImage.getHeight(None), BufferedImage.TYPE_INT_ARGB)
        g2d = bufferedImage.createGraphics()
        g2d.drawImage(toolkitImage, 0, 0, None)
        g2d.dispose()
        return bufferedImage
    

    def getBufferedImage(self, image):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.microemu.device.j2se.J2SEImmutableImage import J2SEImmutableImage
        from ab.org.microemu.device.j2se.J2SEMutableImage import J2SEMutableImage
        bufferedImage = None
        if java_predicate(image, "isMutable"):
            j2seImage = image
            bufferedImage = j2seImage.getImage()
        else:
            j2seImage = image
            bufferedImage = j2seImage.getImage()
        return bufferedImage
    

    def toString(self, bufferedImage):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        commonLabels = CommonLabels.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(" BufferedImage -")
        stringBuffer.append(commonLabels.WIDTH_LABEL)
        stringBuffer.appendint(int(bufferedImage.getWidth()))
        stringBuffer.append(commonLabels.HEIGHT_LABEL)
        stringBuffer.appendint(int(bufferedImage.getHeight()))
        stringBuffer.append(" Type: ")
        stringBuffer.appendint(int(bufferedImage.getType()))
        return unicode(stringBuffer)
# from java.awt.Graphics2D import Graphics2D
# from java.awt.GraphicsConfiguration import GraphicsConfiguration
# from java.awt.GraphicsDevice import GraphicsDevice
# from java.awt.GraphicsEnvironment import GraphicsEnvironment
# from java.awt.Transparency import Transparency
# from java.awt.geom.AffineTransform import AffineTransform
# from java.awt.image.BufferedImage import BufferedImage
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.microemu.device.j2se.J2SEImmutableImage import J2SEImmutableImage
# from org.microemu.device.j2se.J2SEMutableImage import J2SEMutableImage


def _ImageUtil_instance():
    return ImageUtil()

lazy_static(ImageUtil, "instance", _ImageUtil_instance)

