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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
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
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        pass
    

    @java_hints(unusedOriginalImage="Image", image="Image", imageIndex="int", basicColor="BasicColor")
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
        imageData = newBufferedImage.getImageData()
        if imageData.depth == 24:
            width = imageData.width
            height = imageData.height
            bytesPerPixel = java_divide(imageData.depth, Byte.SIZE)
            rx = 0
            gx = 0
            bx = 0
            index3 = 0
            for index in range(0, width):
                for index2 in range(0, height):
                    index3 = (_jw if [_jw for _jw in ((index2 * imageData.bytesPerLine) + (index * bytesPerPixel),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    rx = (((((imageData.data[index3] & 0xFF)) << ((16) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)
                    gx = (((((imageData.data[index3 + 1] & 0xFF)) << ((8) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)
                    bx = (imageData.data[index3 + 2] & 0xFF)
                    if rx != 0 or gx != 0 or bx != 0:
                        imageData.data[index3] = ((int(r) + 128) % 256 - 128)
                        imageData.data[index3 + 1] = ((int(g) + 128) % 256 - 128)
                        imageData.data[index3 + 2] = ((int(b) + 128) % 256 - 128)
    

    @java_hints(unusedOriginalImage="Image", image="Image", imageIndex="int", basicColor="BasicColor")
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
                setattr(openGLESImage.openGLESImageProperties, "redf", basicColor.getRedComponent())
                setattr(openGLESImage.openGLESImageProperties, "greenf", basicColor.getGreenComponent())
                setattr(openGLESImage.openGLESImageProperties, "bluef", basicColor.getBlueComponent())
                return
        newBufferedImage = None
        if java_predicate(image, "isMutable"):
            swtImage = image
            newBufferedImage = swtImage.getImage()
        else:
            swtImage = image
            newBufferedImage = swtImage.getImage()
        MAX = 255.0
        r = ((float(basicColor.red)) / MAX if MAX else java_fdiv((float(basicColor.red)), MAX))
        g = ((float(basicColor.green)) / MAX if MAX else java_fdiv((float(basicColor.green)), MAX))
        b = ((float(basicColor.blue)) / MAX if MAX else java_fdiv((float(basicColor.blue)), MAX))
        rx = 0
        gx = 0
        bx = 0
        imageData = newBufferedImage.getImageData()
        if imageData.depth == 24:
            size = len(imageData.data)
            for index in range(0, size, 4):
                rx = (((((imageData.data[index] & 0xFF)) << ((16) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)
                gx = (((((imageData.data[index + 1] & 0xFF)) << ((8) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)
                bx = (imageData.data[index + 2] & 0xFF)
                rx = java_d2i(rx * r)
                gx = java_d2i(gx * g)
                bx = java_d2i(bx * b)
                imageData.data[index] = ((int(rx) + 128) % 256 - 128)
                imageData.data[index + 1] = ((int(gx) + 128) % 256 - 128)
                imageData.data[index + 2] = ((int(bx) + 128) % 256 - 128)
    

    @java_hints(unusedOriginalImage="Image", image="Image", imageIndex="int", alphaInt="int")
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
    

    @java_hints(image="Image", alphaInt="int")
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
    

    @java_hints(originalImageArray="list[Image]")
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
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            PreLogUtil.putOE(commonStrings.EXCEPTION, self, "getImageArray", e)
            return originalImageArray
    

    @java_hints(imageArray="list[Image]", index="int", image="Image")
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

