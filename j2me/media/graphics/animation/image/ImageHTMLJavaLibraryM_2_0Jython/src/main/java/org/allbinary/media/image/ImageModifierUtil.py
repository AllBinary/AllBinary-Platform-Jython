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

from ab.java.lang.JavaRuntimeStatic import java_new_inner
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.playn.core.Callback import Callback


class ImageModifierUtil(object):
    class ImageCopyCallback(Callback):

        def _init_fields(self):
            if "imageModifierUtil" not in vars(self): self.imageModifierUtil = None
            if "imageArray" not in vars(self): self.imageArray = None
            if "index" not in vars(self): self.index = 0
            if "image" not in vars(self): self.image = None
            if "image3" not in vars(self): self.image3 = None
        

        @java_hints(imageModifierUtil="ImageModifierUtil", imageArray="list[Image]", index="int", image="Image", image3="CoreImage")
        def __init__(self, imageModifierUtil, imageArray, index, image, image3):
            from ab.javax.microedition.lcdui.Image import Image
            from ab.playn.core.CoreImage import CoreImage
            ImageModifierUtil.ImageCopyCallback._init_fields(self)
            self.imageModifierUtil = imageModifierUtil
            self.imageArray = imageArray
            self.index = index
            self.image = image
            self.image3 = image3
        

        @java_hints(resource="object")
        def onSuccess(self, resource):
            from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
            from ab.org.microemu.device.ResourceCallbackStrings import ResourceCallbackStrings
            logUtil = LogUtil.getInstance()
            resourceCallbackStrings = self.imageModifierUtil.resourceCallbackStrings
            logUtil.putF((resourceCallbackStrings.DONE if resourceCallbackStrings.DONE is not None else "null") + (_js if [_js for _js in (self.image.getName(),)][0] is not None else "null"), self, resourceCallbackStrings.HANDLE_IMAGE)
            self.imageModifierUtil.copy(self.imageArray, self.index, self.image, self.image3)
        

        @java_hints(e="BaseException")
        def onFailure(self, e):
            from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
            from ab.org.allbinary.logic.string.StringMaker import StringMaker
            from ab.org.microemu.device.ResourceCallbackStrings import ResourceCallbackStrings
            logUtil = LogUtil.getInstance()
            resourceCallbackStrings = self.imageModifierUtil.resourceCallbackStrings
            logUtil.put(unicode(StringMaker().append(self.imageModifierUtil.commonStrings.EXCEPTION_LABEL).append(resourceCallbackStrings.ERROR).append(self.image.getName())), self, resourceCallbackStrings.HANDLE_IMAGE, e)

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.microemu.device.ResourceCallbackStrings import ResourceCallbackStrings
        from ab.playn.html.HTMLPlaynUtil import HTMLPlaynUtil
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.resourceCallbackStrings = ResourceCallbackStrings.getInstance()
        self.playnUtil = HTMLPlaynUtil.getInstance()
        if "alphaArray" not in vars(self): self.alphaArray = None

    def __init__(self):
        ImageModifierUtil._init_fields(self)
    

    @staticmethod
    def getInstanceOrCreate():
        return ImageModifierUtil()
    

    @java_hints(unusedOriginalImage="Image", image="Image", imageIndex="int", basicColor="BasicColor")
    def setColor(self, unusedOriginalImage, image, imageIndex, basicColor):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        pass
    

    @java_hints(unusedOriginalImage="Image", image="Image", imageIndex="int", basicColor="BasicColor")
    def changeColor(self, unusedOriginalImage, image, imageIndex, basicColor):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        pass
    

    @java_hints(originalImage="Image", image="Image", imageIndex="int", alpha="int")
    def setAlpha(self, originalImage, image, imageIndex, alpha):
        from ab.javax.microedition.lcdui.Image import Image
        alphaF = float(alpha)
        alphaFloat = alphaF / 255.0
        self.setAlphaF(originalImage, image, imageIndex, alphaFloat)
    

    @java_hints(originalImage="Image", image="Image", imageIndex="int", alpha="float")
    def setAlphaF(self, originalImage, image, imageIndex, alpha):
        from ab.javax.microedition.lcdui.Image import Image
        if self.alphaArray[imageIndex]:
            self.alphaArray[imageIndex] = False
            self.setAlpha2(originalImage, image, imageIndex, alpha)
    

    @java_hints(originalImage="Image", image="Image", imageIndex="int", alpha="float")
    def setAlpha2(self, originalImage, image, imageIndex, alpha):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.microemu.device.playn.PlaynImage import PlaynImage
        from ab.playn.core.CoreCanvas import CoreCanvas
        from ab.playn.core.CoreImage import CoreImage
        from ab.playn.core.ImageImpl import ImageImpl
        htmlImage = image
        canvasImage = htmlImage.getImage()
        originalPlaynImage = (originalImage).getImage()
        canvas = self.playnUtil.getCanvas(canvasImage)
        canvas.clear()
        canvas.setAlpha(alpha)
        canvas.draw(originalPlaynImage, 0.0, 0.0)
    

    @java_hints(image="Image", alpha="float")
    def setAlpha3(self, image, alpha):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.microemu.device.playn.PlaynImage import PlaynImage
        from ab.playn.core.CoreCanvas import CoreCanvas
        from ab.playn.core.ImageImpl import ImageImpl
        alphaF = alpha
        alphaFloat = alphaF / 255.0
        htmlImage = image
        canvasImage = htmlImage.getImage()
        canvas = self.playnUtil.getCanvas(canvasImage)
        canvas.setAlpha(alphaFloat)
    

    @java_hints(originalImageArray="list[Image]")
    def getImageArray(self, originalImageArray):
        from ab.javax.microedition.lcdui.Image import Image
        size = len(originalImageArray)
        self.alphaArray = [False] * (size)
        imageArray = [None] * (size)
        for index in range(0, size):
            imageArray[index] = originalImageArray[index]
            self.handleImage(imageArray, index, originalImageArray[index])
        return imageArray
    

    @java_hints(imageArray="list[Image]", index="int", image="Image")
    def handleImage(self, imageArray, index, image):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.microemu.device.playn.PlaynImage import PlaynImage
        from ab.playn.core.CoreImage import CoreImage
        image3 = (image).getImage()
        if image3 is not None:
            if java_predicate(image3, "isReady") or image3.width() + image3.height() <= 0 or image.getName() == self.resourceCallbackStrings.FROM_DATA:
                self.copy(imageArray, index, image, image3)
            else:
                callback = java_new_inner(self, ImageModifierUtil.ImageCopyCallback, self, imageArray, index, image, image3)
                image3.addCallback(callback)
        else:
            self.logUtil.putF((self.resourceCallbackStrings.NULL if self.resourceCallbackStrings.NULL is not None else "null") + java_str(java_predicate(image, "isMutable")), self, self.resourceCallbackStrings.HANDLE_IMAGE)
    

    @java_hints(imageArray="list[Image]", index="int", image="Image", image3="CoreImage")
    def copy(self, imageArray, index, image, image3):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.playn.core.CoreImage import CoreImage
        try:
            image2 = Image.createImageWH(int(image3.width()), int(image3.height()))
            graphics = image2.getGraphics()
            graphics.drawImage(image, 0, 0, Anchor.TOP_LEFT)
            imageArray[index] = image2
        except Exception as e:
            self.logUtil.putF((self.commonStrings.EXCEPTION_LABEL if self.commonStrings.EXCEPTION_LABEL is not None else "null") + (self.resourceCallbackStrings.DONE if self.resourceCallbackStrings.DONE is not None else "null"), self, self.resourceCallbackStrings.HANDLE_IMAGE)
    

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
# from playn.core.CoreCanvas import CoreCanvas
# from playn.core.CoreImage import CoreImage
# from playn.core.ImageImpl import ImageImpl
# from playn.html.HTMLPlaynUtil import HTMLPlaynUtil


