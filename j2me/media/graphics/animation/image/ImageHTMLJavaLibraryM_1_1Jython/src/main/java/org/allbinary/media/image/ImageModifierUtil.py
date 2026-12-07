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


class ImageModifierUtil(object):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.microemu.device.ResourceCallbackStrings import ResourceCallbackStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.resourceCallbackStrings = ResourceCallbackStrings.getInstance()
        if "alphaArray" not in vars(self): self.alphaArray = None

    def __init__(self):
        ImageModifierUtil._init_fields(self)
    

    @staticmethod
    def getInstanceOrCreate():
        return ImageModifierUtil()
    

    def setColor(self, unusedOriginalImage, image, imageIndex, basicColor):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        pass
    

    def changeColor(self, unusedOriginalImage, image, imageIndex, basicColor):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        pass
    

    def setAlpha(self, originalImage, image, imageIndex, alpha):
        from ab.javax.microedition.lcdui.Image import Image
        alphaF = float(alpha)
        alphaFloat = alphaF / 255.0
        self.setAlphaF(originalImage, image, imageIndex, alphaFloat)
    

    def setAlphaF(self, originalImage, image, imageIndex, alpha):
        from ab.javax.microedition.lcdui.Image import Image
        if self.alphaArray[imageIndex]:
            self.alphaArray[imageIndex] = False
            self.setAlpha2(originalImage, image, imageIndex, alpha)
    

    def setAlpha2(self, originalImage, image, imageIndex, alpha):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.microemu.device.playn.PlaynImage import PlaynImage
        from ab.playn.core.Canvas import Canvas
        from ab.playn.core.CanvasImage import CanvasImage
        htmlImage = image
        canvasImage = htmlImage.getImage()
        originalPlaynImage = (originalImage).getImage()
        canvas = canvasImage.canvas()
        canvas.clear()
        canvas.setAlpha(alpha)
        canvas.drawImage(originalPlaynImage, 0, 0)
    

    def setAlpha3(self, image, alpha):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.microemu.device.playn.PlaynImage import PlaynImage
        from ab.playn.core.Canvas import Canvas
        from ab.playn.core.CanvasImage import CanvasImage
        alphaF = alpha
        alphaFloat = alphaF / 255.0
        htmlImage = image
        canvasImage = htmlImage.getImage()
        canvas = canvasImage.canvas()
        canvas.setAlpha(alphaFloat)
    

    def getImageArray(self, originalImageArray):
        from ab.javax.microedition.lcdui.Image import Image
        size = len(originalImageArray)
        self.alphaArray = [False] * (size)
        imageArray = [None] * (size)
        for index in range(0, size):
            imageArray[index] = originalImageArray[index]
            self.handleImage(imageArray, index, originalImageArray[index])
        return imageArray
    

    def handleImage(self, imageArray, index, image):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.microemu.device.playn.PlaynImage import PlaynImage
        from ab.playn.core.util.Callback import Callback
        image3 = (image).getImage()
        if image3 is not None:
            if java_predicate(image3, "isReady") or image3.width() + image3.height() <= 0 or image.getName() == self.resourceCallbackStrings.FROM_DATA:
                self.copy(imageArray, index, image, image3)
            else:
                _java_listener_owner = self
                class _JavaListenerN68494(Callback):
            
                    

                    def onSuccess(self, resource):
                        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
                        logUtil = LogUtil.getInstance()
                        logUtil.putF(unicode(_java_listener_owner.resourceCallbackStrings.DONE) + image.getName(), self, _java_listener_owner.resourceCallbackStrings.HANDLE_IMAGE)
                        (self if hasattr(self, "copy") else _java_listener_owner).copy(imageArray, index, image, image3)
                    

                    def onFailure(self, e):
                        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
                        from ab.org.allbinary.logic.string.StringMaker import StringMaker
                        logUtil = LogUtil.getInstance()
                        logUtil.putF(unicode(StringMaker().append(_java_listener_owner.commonStrings.EXCEPTION_LABEL).append(_java_listener_owner.resourceCallbackStrings.ERROR).append(image.getName())), self, _java_listener_owner.resourceCallbackStrings.HANDLE_IMAGE)
                callback = _JavaListenerN68494()
            
                image3.addCallback(callback)
        else:
            self.logUtil.putF(self.resourceCallbackStrings.NULL + java_predicate(image, "isMutable"), self, self.resourceCallbackStrings.HANDLE_IMAGE)
    

    def copy(self, imageArray, index, image, image3):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.Anchor import Anchor
        try:
            image2 = Image.createImageWH(image3.width(), image3.height())
            graphics = image2.getGraphics()
            graphics.drawImage(image, 0, 0, Anchor.TOP_LEFT)
            imageArray[index] = image2
        except Exception as e:
            self.logUtil.putF(self.commonStrings.EXCEPTION_LABEL + self.resourceCallbackStrings.DONE, self, self.resourceCallbackStrings.HANDLE_IMAGE)
    

    def reset(self):
        size = len(self.alphaArray)
        for index in range(0, size):
            self.alphaArray[index] = True
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.microemu.device.playn.PlaynImage import PlaynImage
# from org.microemu.device.ResourceCallbackStrings import ResourceCallbackStrings
# from playn.core.Canvas import Canvas
# from playn.core.CanvasImage import CanvasImage
# from playn.core.util.Callback import Callback


