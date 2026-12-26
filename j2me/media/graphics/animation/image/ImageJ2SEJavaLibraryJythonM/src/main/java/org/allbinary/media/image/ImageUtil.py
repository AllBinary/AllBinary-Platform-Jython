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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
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
    

    @java_hints(width="int", height="int")
    def create(self, width, height):
        graphicsConfiguration = self.getDefaultConfiguration()
        return graphicsConfiguration.createCompatibleImage(width, height, Transparency.TRANSLUCENT)
    

    # throws Exception
    @java_hints(bufferedImageArray="list[BufferedImage]", percent="int", scale="bool")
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
    @java_hints(bufferedImageArray="list[BufferedImage]", percent="float", scale="bool")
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
    @java_hints(bufferedImageArray="list[BufferedImage]", width="int", height="int", scale="bool")
    def createBufferedImage3(self, bufferedImageArray, width, height, scale):
        size = len(bufferedImageArray)
        scaledBufferedImageArray = [None] * (size)
        for index in range(0, size):
            scaledBufferedImageArray[index] = self.createBufferedImage(bufferedImageArray[index], width, height, scale)
        return scaledBufferedImageArray
    

    # throws Exception
    @java_hints(bufferedImage="BufferedImage", newWidth="int", newHeight="int")
    def createBufferedImageForSave(self, bufferedImage, newWidth, newHeight):
        return self.createBufferedImage(bufferedImage, newWidth, newHeight, True)
    

    # throws Exception
    @java_hints(bufferedImage="BufferedImage", newWidth="int", newHeight="int", scale="bool")
    def createBufferedImage(self, bufferedImage, newWidth, newHeight, scale):
        return self.createBufferedImageAllowTranslate(bufferedImage, newWidth, newHeight, scale, False)
    

    # throws Exception
    @java_hints(bufferedImage="BufferedImage", newWidth="int", newHeight="int", scale="bool", allowTranslate="bool")
    def createBufferedImageAllowTranslate(self, bufferedImage, newWidth, newHeight, scale, allowTranslate):
        width = bufferedImage.getWidth()
        height = bufferedImage.getHeight()
        d_newWidth = float(newWidth)
        d_newHeight = float(newHeight)
        widthRatio = (d_newWidth / width if width else java_fdiv(d_newWidth, width))
        heightRatio = (d_newHeight / height if height else java_fdiv(d_newHeight, height))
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
    @java_hints(bufferedImage="BufferedImage", newWidth="int", newHeight="int")
    def createBufferedImageWithLargerCanvas(self, bufferedImage, newWidth, newHeight):
        width = bufferedImage.getWidth()
        height = bufferedImage.getHeight()
        d_newWidth = float(newWidth)
        d_newHeight = float(newHeight)
        widthRatio = (d_newWidth / width if width else java_fdiv(d_newWidth, width))
        heightRatio = (d_newHeight / height if height else java_fdiv(d_newHeight, height))
        dx2 = java_d2i((float(newWidth) - width))
        dy2 = java_d2i((float(newHeight) - height))
        dx = java_idiv(dx2, 2)
        dy = java_idiv(dy2, 2)
        dx4 = java_idiv(dx2, 4)
        dy4 = java_idiv(dy2, 4)
        newBufferedImage = BufferedImage(newWidth, newHeight, BufferedImage.TYPE_INT_ARGB_PRE)
        graphics = newBufferedImage.createGraphics()
        graphics.drawImage(bufferedImage, dx4, dy4, None)
        return newBufferedImage
    

    @java_hints(toolkitImage="Image")
    def convertToBufferedImage(self, toolkitImage):
        from ab.javax.microedition.lcdui.Image import Image
        if toolkitImage is None:
            return None
        bufferedImage = BufferedImage(toolkitImage.getWidth(None), toolkitImage.getHeight(None), BufferedImage.TYPE_INT_ARGB)
        g2d = bufferedImage.createGraphics()
        g2d.drawImage(toolkitImage, 0, 0, None)
        g2d.dispose()
        return bufferedImage
    

    @java_hints(image="Image")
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
    

    @java_hints(bufferedImage="BufferedImage")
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

