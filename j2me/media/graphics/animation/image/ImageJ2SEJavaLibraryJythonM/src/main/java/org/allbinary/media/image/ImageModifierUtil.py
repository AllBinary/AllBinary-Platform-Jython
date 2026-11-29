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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageModifierUtil(object):
    instance = None

    def _init_fields(self):
        self.imageUtil = ImageUtil.getInstance()
        self.colorArray = [0] * (1)

    def __init__(self):
        ImageModifierUtil._init_fields(self)
    

    @staticmethod
    def getInstanceOrCreate():
        return ImageModifierUtil.instance
    

    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        pass
    

    def setColor(self, unusedOriginalImage, image, imageIndex, basicColor):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        newBufferedImage = self.imageUtil.getBufferedImage(image)
        r = basicColor.red
        g = basicColor.green
        b = basicColor.blue
        width = image.getWidth()
        height = image.getHeight()
        colorModel = None
        dataElements = None
        ax = 0
        rx = 0
        gx = 0
        bx = 0
        for index in range(0, width):
            for index2 in range(0, height):
                colorModel = newBufferedImage.getColorModel()
                dataElements = newBufferedImage.getRaster().getDataElements(index, index2, None)
                ax = colorModel.getAlpha(dataElements)
                rx = colorModel.getRed(dataElements)
                gx = colorModel.getGreen(dataElements)
                bx = colorModel.getBlue(dataElements)
                if rx != 0 or gx != 0 or bx != 0:
                    newBufferedImage.setRGB(index, index2, (((((ax) << ((24) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) | (((((r) << ((16) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) | (((((g) << ((8) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) | (b))
    

    def changeColor(self, unusedOriginalImage, image, imageIndex, basicColor):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        newBufferedImage = self.imageUtil.getBufferedImage(image)
        MAX = 255.0
        r = (float(basicColor.red)) / MAX
        g = (float(basicColor.green)) / MAX
        b = (float(basicColor.blue)) / MAX
        width = image.getWidth()
        height = image.getHeight()
        colorModel = None
        dataElements = None
        ax = 0
        rx = 0
        gx = 0
        bx = 0
        for index in range(0, width):
            for index2 in range(0, height):
                colorModel = newBufferedImage.getColorModel()
                dataElements = newBufferedImage.getRaster().getDataElements(index, index2, None)
                ax = colorModel.getAlpha(dataElements)
                rx = colorModel.getRed(dataElements)
                gx = colorModel.getGreen(dataElements)
                bx = colorModel.getBlue(dataElements)
                rx = int(rx * r)
                gx = int(gx * g)
                bx = int(bx * b)
                newBufferedImage.setRGB(index, index2, (((((ax) << ((24) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) | (((((rx) << ((16) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) | (((((gx) << ((8) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) | (bx))
    

    def setAlpha(self, unusedOriginalImage, image, imageIndex, alphaInt):
        from ab.javax.microedition.lcdui.Image import Image
        alpha = ((int(alphaInt) + 128) % 256 - 128)
        newBufferedImage = self.imageUtil.getBufferedImage(image)
        width = image.getWidth()
        height = image.getHeight()
        raster = newBufferedImage.getAlphaRaster()
        for index in range(0, width):
            for index2 in range(0, height):
                raster.getPixel(index, index2, self.colorArray)
                self.colorArray[0] = alpha & self.colorArray[0]
                raster.setPixel(index, index2, self.colorArray)
    

    def getImageArray(self, originalImageArray):
        from ab.org.allbinary.media.image.ImageCreationUtil import ImageCreationUtil
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            newImageArray = [None] * (len(originalImageArray))
            size = len(newImageArray)
            originalImage = None
            for index in range(0, size):
                originalImage = originalImageArray[index]
                image = ImageCreationUtil.getInstance().createImageWH(originalImage.getWidth(), originalImage.getHeight())
                image.getGraphics().drawImage(originalImage, 0, 0, Anchor.TOP_LEFT)
                newImageArray[index] = image
            return newImageArray
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            PreLogUtil.putOE(commonStrings.EXCEPTION, self, "getImageArray", e)
            return originalImageArray
    

    def handleImage(self, imageArray, index, image):
        from ab.javax.microedition.lcdui.Image import Image
        pass
    

    def reset(self):
        pass
# from java.awt.image.BufferedImage import BufferedImage
# from java.awt.image.ColorModel import ColorModel
# from java.awt.image.WritableRaster import WritableRaster
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.media.image.ImageUtil import ImageUtil


def _ImageModifierUtil_instance():
    return ImageModifierUtil()

lazy_static(ImageModifierUtil, "instance", _ImageModifierUtil_instance)

