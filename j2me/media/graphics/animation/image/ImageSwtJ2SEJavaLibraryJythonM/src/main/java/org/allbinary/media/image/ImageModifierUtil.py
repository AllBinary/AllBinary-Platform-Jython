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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageModifierUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.imageCopyUtil = ImageCopyUtil.getInstance()
        self.features = Features.getInstance()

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
        from ab.org.eclipse.swt.graphics.ImageData import ImageData
        from ab.org.microemu.device.swt.SwtImmutableImage import SwtImmutableImage
        from ab.org.microemu.device.swt.SwtMutableImage import SwtMutableImage
        newBufferedImage = None
        if java_predicate(image, "isMutable"):
            swtImage = image
            newBufferedImage = swtImage.getImage()
        else:
            swtImage = image
            newBufferedImage = swtImage.getImage()
        r = basicColor.red
        g = basicColor.green
        b = basicColor.blue
        width = image.getWidth()
        height = image.getHeight()
        imageData = newBufferedImage.getImageData()
        if imageData.depth == 24:
            rx = 0
            gx = 0
            bx = 0
            index3 = 0
            for index in range(0, width):
                for index2 in range(0, height):
                    index3 = (index2 * imageData.bytesPerLine) + (index * 4)
                    rx = (imageData.data[index3] & 0xFF) << 16
                    gx = (imageData.data[index3 + 1] & 0xFF) << 8
                    bx = (imageData.data[index3 + 2] & 0xFF)
                    if rx != 0 or gx != 0 or bx != 0:
                        imageData.data[index3] = ((int(r) + 128) % 256 - 128)
                        imageData.data[index3 + 1] = ((int(g) + 128) % 256 - 128)
                        imageData.data[index3 + 2] = ((int(b) + 128) % 256 - 128)
    

    def changeColor(self, unusedOriginalImage, image, imageIndex, basicColor):
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.image.opengles.ModifierOpenGLESImageProcessor import ModifierOpenGLESImageProcessor
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        from ab.org.eclipse.swt.graphics.ImageData import ImageData
        from ab.org.microemu.device.swt.SwtImmutableImage import SwtImmutableImage
        from ab.org.microemu.device.swt.SwtMutableImage import SwtMutableImage
        if self.features.isFeature(OpenGLFeatureFactory.getInstance().OPENGL):
            if image.getType() >= OpenGLESImage.TYPE:
                openGLESImage = SwtOpenGLESImageBridge.getOpenGLESImage(image)
                openGLESImage.imageProcessor = ModifierOpenGLESImageProcessor.getInstance()
                openGLESImage.openGLESImageProperties.redf = basicColor.getRedComponent()
                openGLESImage.openGLESImageProperties.greenf = basicColor.getGreenComponent()
                openGLESImage.openGLESImageProperties.bluef = basicColor.getBlueComponent()
                return
        newBufferedImage = None
        if java_predicate(image, "isMutable"):
            swtImage = image
            newBufferedImage = swtImage.getImage()
        else:
            swtImage = image
            newBufferedImage = swtImage.getImage()
        MAX = 255.0
        r = (float(basicColor.red)) / MAX
        g = (float(basicColor.green)) / MAX
        b = (float(basicColor.blue)) / MAX
        rx = 0
        gx = 0
        bx = 0
        imageData = newBufferedImage.getImageData()
        if imageData.depth == 24:
            size = len(imageData.data)
            for index in range(0, size, 4):
                rx = (imageData.data[index] & 0xFF) << 16
                gx = (imageData.data[index + 1] & 0xFF) << 8
                bx = (imageData.data[index + 2] & 0xFF)
                rx = int(rx * r)
                gx = int(gx * g)
                bx = int(bx * b)
                imageData.data[index] = ((int(rx) + 128) % 256 - 128)
                imageData.data[index + 1] = ((int(gx) + 128) % 256 - 128)
                imageData.data[index + 2] = ((int(bx) + 128) % 256 - 128)
    

    def setAlpha(self, unusedOriginalImage, image, imageIndex, alphaInt):
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.image.opengles.ModifierOpenGLESImageProcessor import ModifierOpenGLESImageProcessor
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        if self.features.isFeature(OpenGLFeatureFactory.getInstance().OPENGL):
            if image.getType() >= OpenGLESImage.TYPE:
                openGLESImage = SwtOpenGLESImageBridge.getOpenGLESImage(image)
                openGLESImage.imageProcessor = ModifierOpenGLESImageProcessor.getInstance()
                openGLESImage.openGLESImageProperties.alphaf = (float(alphaInt)) / 255.0
                return
        self.setAlphaSWT(image, alphaInt)
    

    def setAlphaSWT(self, image, alphaInt):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.microemu.device.swt.SwtImmutableImage import SwtImmutableImage
        from ab.org.microemu.device.swt.SwtMutableImage import SwtMutableImage
        alpha = ((int(alphaInt) + 128) % 256 - 128)
        newBufferedImage = None
        if java_predicate(image, "isMutable"):
            swtImage = image
            newBufferedImage = swtImage.getImage()
        else:
            swtImage = image
            newBufferedImage = swtImage.getImage()
        newBufferedImage.getImageData().alpha = alpha
    

    def getImageArray(self, originalImageArray):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        try:
            newImageArray = [None] * (len(originalImageArray))
            size = len(newImageArray)
            originalImage = None
            for index in range(0, size):
                originalImage = originalImageArray[index]
                image = self.imageCopyUtil.createImage(originalImage)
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
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.image.opengles.ModifierOpenGLESImageProcessor import ModifierOpenGLESImageProcessor
# from org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.eclipse.swt.graphics.ImageData import ImageData
# from org.microemu.device.swt.SwtImmutableImage import SwtImmutableImage
# from org.microemu.device.swt.SwtMutableImage import SwtMutableImage
from ab.org.allbinary.media.image.ImageCopyUtil import ImageCopyUtil


def _ImageModifierUtil_instance():
    return ImageModifierUtil()

lazy_static(ImageModifierUtil, "instance", _ImageModifierUtil_instance)

