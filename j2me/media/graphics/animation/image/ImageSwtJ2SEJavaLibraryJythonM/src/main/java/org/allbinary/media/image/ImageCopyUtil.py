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
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageCopyUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.graphics.opengles.OpenGLUtil import OpenGLUtil
        from ab.org.allbinary.image.opengles.OpenGLESImageExclusionUtil import OpenGLESImageExclusionUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.gameFeatureFactory = GameFeatureFactory.getInstance()
        self.features = Features.getInstance()
        self.openGLFeatureFactory = OpenGLFeatureFactory.getInstance()
        self.openGLUtil = OpenGLUtil.getInstance()
        self.openGLESImageExclusionUtil = OpenGLESImageExclusionUtil.getInstance()
        self.NO_COPY = "SWT should not copy images after initial loading as the alpha is not honored"
        self.UNABLE = "Unable to scale image without dimensions"
        self.INFORMATION = "about_"
        self.LEADERBOARD = "leaderboard"
    

    @staticmethod
    def getInstance():
        return ImageCopyUtil.instance
    

    def __init__(self):
        ImageCopyUtil._init_fields(self)
    

    # throws Exception
    @java_hints(originalImage="Image")
    def createImageForRotation(self, originalImage):
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.javax.microedition.lcdui.Image import Image
        if self.features.isFeature(self.openGLFeatureFactory.OPENGL):
            image = originalImage
            image = SwtOpenGLESImageBridge.addImage(self.openGLUtil, image)
            return image
        else:
            return self.createImage(originalImage)
    

    # throws Exception
    @java_hints(originalImage="Image")
    def createImage(self, originalImage):
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        from ab.org.microemu.app.ui.swt.SwtDeviceComponent import SwtDeviceComponent
        from ab.org.microemu.device.swt.SwtImmutableImage import SwtImmutableImage
        from ab.org.microemu.device.swt.SwtMutableImage import SwtMutableImage
        if not (self.features.isFeature(self.gameFeatureFactory.POST_IMAGE_LOADING_MODIFICATION)):
            self.logUtil.putF(self.NO_COPY, self, self.commonStrings.CONSTRUCTOR)
            return originalImage
        originalImage2 = originalImage
        if self.features.isFeature(self.openGLFeatureFactory.OPENGL):
            if originalImage.getType() >= OpenGLESImage.TYPE:
                openGLESImage = SwtOpenGLESImageBridge.getOpenGLESImage(originalImage)
                originalImage2 = SwtOpenGLESImageBridge.getBitmapImage(openGLESImage)
        image = None
        if java_predicate(originalImage2, "isMutable"):
            originalMutableImage = originalImage2
            image = SwtMutableImage(SwtDeviceComponent.createImage(originalMutableImage.image.getImageData()))
        else:
            originalImmutableImage = originalImage2
            image = SwtMutableImage(SwtDeviceComponent.createImage(originalImmutableImage.image.getImageData()))
        image = SwtOpenGLESImageBridge.addImage(self.openGLUtil, image)
        return image
    

    # throws Exception
    @java_hints(originalImage="Image", width="int", height="int", mutable="bool")
    def createImageWH(self, originalImage, width, height, mutable):
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        from ab.org.eclipse.swt.graphics.ImageData import ImageData
        from ab.org.microemu.app.ui.swt.SwtDeviceComponent import SwtDeviceComponent
        from ab.org.microemu.device.swt.PostLoadSwtImmutableImageProcessor import PostLoadSwtImmutableImageProcessor
        from ab.org.microemu.device.swt.PostLoadSwtMutableImageProcessor import PostLoadSwtMutableImageProcessor
        from ab.org.microemu.device.swt.SwtImmutableImage import SwtImmutableImage
        from ab.org.microemu.device.swt.SwtMutableImage import SwtMutableImage
        originalImage2 = originalImage
        if not (self.features.isFeature(self.gameFeatureFactory.POST_IMAGE_LOADING_MODIFICATION)):
            self.logUtil.putF(self.NO_COPY, self, self.commonStrings.CONSTRUCTOR)
            return originalImage
        if self.features.isFeature(self.openGLFeatureFactory.OPENGL):
            if SwtOpenGLESImageBridge.isCustomScaling(self.openGLESImageExclusionUtil, originalImage):
                return self.createImage2(originalImage, width, height, mutable)
            if originalImage.getType() >= OpenGLESImage.TYPE:
                openGLESImage = SwtOpenGLESImageBridge.getOpenGLESImage(originalImage)
                originalImage2 = SwtOpenGLESImageBridge.getBitmapImage(openGLESImage)
        image = None
        if java_predicate(originalImage2, "isMutable") and mutable:
            originalMutableImage = originalImage2
            if originalMutableImage.getImage() is not None:
                imageData2 = originalMutableImage.image.getImageData()
                imageData = imageData2.scaledTo(width, height)
                image = SwtMutableImage(getattr(SwtDeviceComponent, "createImage_j1_2", SwtDeviceComponent.createImage)(imageData))
            else:
                image = SwtMutableImage(originalMutableImage.getName(), PostLoadSwtMutableImageProcessor(originalMutableImage))
        else:
            originalImmutableImage = originalImage2
            if originalImmutableImage.getImage() is not None:
                imageData2 = originalImmutableImage.image.getImageData()
                if width > 0 and height > 0:
                    imageData = imageData2.scaledTo(width, height)
                    image = SwtImmutableImage(originalImage.getName(), getattr(SwtDeviceComponent, "createImage_j1_2", SwtDeviceComponent.createImage)(imageData))
                else:
                    self.logUtil.putF(self.UNABLE, self, self.commonStrings.CONSTRUCTOR)
                    image = SwtImmutableImage(originalImmutableImage.getName(), PostLoadSwtImmutableImageProcessor(originalImmutableImage))
            else:
                image = SwtImmutableImage(originalImmutableImage.getName(), PostLoadSwtImmutableImageProcessor(originalImmutableImage))
        image = SwtOpenGLESImageBridge.addImage(self.openGLUtil, image)
        return image
    

    # throws Exception
    @java_hints(originalImage="Image", width="int", height="int", mutable="bool")
    def createImage2(self, originalImage, width, height, mutable):
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.image.opengles.OpenGLESDeviceImageTranslate import OpenGLESDeviceImageTranslate
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        from ab.org.allbinary.image.opengles.OpenGLESImageProperties import OpenGLESImageProperties
        from ab.org.eclipse.swt.graphics.ImageData import ImageData
        from ab.org.microemu.app.ui.swt.SwtDeviceComponent import SwtDeviceComponent
        from ab.org.microemu.device.swt.PostLoadSwtImmutableImageProcessor import PostLoadSwtImmutableImageProcessor
        from ab.org.microemu.device.swt.PostLoadSwtMutableImageProcessor import PostLoadSwtMutableImageProcessor
        from ab.org.microemu.device.swt.SwtImmutableImage import SwtImmutableImage
        from ab.org.microemu.device.swt.SwtMutableImage import SwtMutableImage
        originalImage2 = originalImage
        if not (self.features.isFeature(self.gameFeatureFactory.POST_IMAGE_LOADING_MODIFICATION)):
            self.logUtil.putF(self.NO_COPY, self, self.commonStrings.CONSTRUCTOR)
            return originalImage
        image = None
        if self.features.isFeature(self.openGLFeatureFactory.OPENGL):
            displayInfoSingleton = DisplayInfoSingleton.getInstance()
            if originalImage.getType() >= OpenGLESImage.TYPE:
                openGLESImage = SwtOpenGLESImageBridge.getOpenGLESImage(originalImage)
                openGLESImageProperties = openGLESImage.openGLESImageProperties
                openGLWidth = openGLESImage.openGLBitmap.getWidth()
                openGLHeight = openGLESImage.openGLBitmap.getHeight()
                setattr(openGLESImageProperties, "scaleX", (setattr(openGLESImageProperties, "scaleX2", [_jv1 for _jv1 in ((((float(width)) / float(openGLWidth) if float(openGLWidth) else java_fdiv((float(width)), float(openGLWidth)))),)][0]) or _jv1))
                setattr(openGLESImageProperties, "scaleY", (setattr(openGLESImageProperties, "scaleY2", [_jv1 for _jv1 in ((((float(height)) / float(openGLHeight) if float(openGLHeight) else java_fdiv((float(height)), float(openGLHeight)))),)][0]) or _jv1))
                openGLESImageProperties.scaleX = openGLESImageProperties.scaleX * 0.75
                openGLESImageProperties.scaleY = openGLESImageProperties.scaleY * 0.75
                if originalImage.getHeight() % 2 != 0:
                    openGLESImageProperties.scaleX2 += (1.0 / float(openGLWidth) if float(openGLWidth) else java_fdiv(1.0, float(openGLWidth)))
                    openGLESImageProperties.scaleY2 += (1.0 / float(openGLHeight) if float(openGLHeight) else java_fdiv(1.0, float(openGLHeight)))
                image = SwtOpenGLESImageBridge.asImage(openGLESImage)
            else:
                image = originalImage
                openGLESImage = SwtOpenGLESImageBridge.getOpenGLESImage(SwtOpenGLESImageBridge.addImage(self.openGLUtil, image))
                openGLESImageProperties = openGLESImage.openGLESImageProperties
                setattr(openGLESImageProperties, "scaleX", (setattr(openGLESImageProperties, "scaleX2", [_jv1 for _jv1 in (float((java_fdiv((float(width)), openGLESImage.getWidth()))),)][0]) or _jv1))
                setattr(openGLESImageProperties, "scaleY", (setattr(openGLESImageProperties, "scaleY2", [_jv1 for _jv1 in (float((java_fdiv((float(height)), openGLESImage.getHeight()))),)][0]) or _jv1))
                if image.getName().startswith(self.INFORMATION):
                    openGLESImage.openGLESImageTranslate = OpenGLESDeviceImageTranslate()
                    openGLESDeviceImageTranslate = openGLESImage.openGLESImageTranslate
                    openGLESDeviceImageTranslate.translateX = java_fdiv(java_fdiv(displayInfoSingleton.getLastWidth(), 1.4), openGLESImageProperties.scaleX)
                    openGLESDeviceImageTranslate.translateY = java_fdiv(java_divide(displayInfoSingleton.getLastHeight(), 4), openGLESImageProperties.scaleY)
                    openGLESImageProperties.scaleX = openGLESImageProperties.scaleX * 0.25
                    openGLESImageProperties.scaleY = openGLESImageProperties.scaleY * 0.25
                else:
                    openGLESImageProperties.scaleX = openGLESImageProperties.scaleX * 0.75
                    openGLESImageProperties.scaleY = openGLESImageProperties.scaleY * 0.75
                    if image.getName().startswith(self.LEADERBOARD):
                        openGLESImage.openGLESImageTranslate = OpenGLESDeviceImageTranslate()
                        openGLESDeviceImageTranslate = openGLESImage.openGLESImageTranslate
                        openGLESDeviceImageTranslate.translateX = java_fdiv(java_divide(-displayInfoSingleton.getLastWidth(), 40), openGLESImageProperties.scaleX)
                    if image.getName().startswith(self.LEADERBOARD):
                        pass
                    else:
                        openGLESImageProperties.scaleX = 1.0
                        openGLESImageProperties.scaleY = 1.0
                image = SwtOpenGLESImageBridge.asImage(openGLESImage)
        else:
            if java_predicate(originalImage2, "isMutable") and mutable:
                originalMutableImage = originalImage2
                if originalMutableImage.getImage() is not None:
                    imageData2 = originalMutableImage.image.getImageData()
                    imageData = imageData2.scaledTo(width, height)
                    image = SwtMutableImage(getattr(SwtDeviceComponent, "createImage_j1_2", SwtDeviceComponent.createImage)(imageData))
                else:
                    image = SwtMutableImage(originalMutableImage.getName(), PostLoadSwtMutableImageProcessor(originalMutableImage))
            else:
                originalImmutableImage = originalImage2
                if originalImmutableImage.getImage() is not None:
                    imageData2 = originalImmutableImage.image.getImageData()
                    imageData = imageData2.scaledTo(width, height)
                    image = SwtImmutableImage(originalImage.getName(), getattr(SwtDeviceComponent, "createImage_j1_2", SwtDeviceComponent.createImage)(imageData))
                else:
                    image = SwtImmutableImage(originalImmutableImage.getName(), PostLoadSwtImmutableImageProcessor(originalImmutableImage))
            image = SwtOpenGLESImageBridge.addImage(self.openGLUtil, image)
        return image
    

    # throws Exception
    @java_hints(originalImage="Image", canvasScale="float", resize="bool")
    def createImageScale(self, originalImage, canvasScale, resize):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.eclipse.swt.graphics.ImageData import ImageData
        from ab.org.microemu.device.swt.SwtImmutableImage import SwtImmutableImage
        from ab.org.microemu.device.swt.SwtMutableImage import SwtMutableImage
        if not (self.features.isFeature(self.gameFeatureFactory.POST_IMAGE_LOADING_MODIFICATION)):
            self.logUtil.putF(self.NO_COPY, self, self.commonStrings.CONSTRUCTOR)
            return originalImage
        newWidth = int((originalImage.getWidth() * canvasScale))
        newHeight = int((originalImage.getHeight() * canvasScale))
        if resize:
            if newWidth < newHeight:
                newWidth = newHeight
            if newHeight < newWidth:
                newHeight = newWidth
        image = self.createImageWH(originalImage, newWidth, newHeight, True)
        if java_predicate(image, "isMutable"):
            originalImageData = (originalImage.getImage()).getImageData()
            mutableImage2 = image
            halfWidthDelta = java_divide((newWidth - originalImage.getWidth()), 2)
            halfHeightDelta = java_divide((newHeight - originalImage.getHeight()), 2)
            originalPixelArray = [0] * (originalImage.getWidth() * originalImage.getHeight())
            newPixelArray = [0] * (image.getWidth() * image.getHeight())
            width = originalImage.getWidth()
            height = originalImage.getHeight()
            for i in range(0, height):
                getattr(originalImageData, "getPixels_j5_2", originalImageData.getPixels)(0, i, width, originalPixelArray, ((_jw if [_jw for _jw in (i * width,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
            for index in range(halfWidthDelta, width):
                for index2 in range(halfHeightDelta, height):
                    newPixelArray[index + (index2 * width)] = originalPixelArray[(index - halfWidthDelta) + ((index2 - halfHeightDelta) * width)]
            (lambda _jvr: getattr(_jvr, "setPixels_j5_2", _jvr.setPixels) if type(_jvr).__name__ == "ImageData" else _jvr.setPixels)((mutableImage2.getImage()).getImageData())(0, 0, image.getWidth(), newPixelArray, 0)
            return image
        else:
            originalImmutableImage = image
            originalImageData = (originalImage.getImage()).getImageData()
            halfWidthDelta = java_divide((newWidth - originalImage.getWidth()), 2)
            halfHeightDelta = java_divide((newHeight - originalImage.getHeight()), 2)
            originalPixelArray = [0] * (originalImage.getWidth() * originalImage.getHeight())
            newPixelArray = [0] * (image.getWidth() * image.getHeight())
            width = originalImage.getWidth()
            height = originalImage.getHeight()
            for i in range(0, height):
                getattr(originalImageData, "getPixels_j5_2", originalImageData.getPixels)(0, i, width, originalPixelArray, ((_jw if [_jw for _jw in (i * width,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
            for index in range(halfWidthDelta, width):
                for index2 in range(halfHeightDelta, height):
                    newPixelArray[index + (index2 * width)] = originalPixelArray[(index - halfWidthDelta) + ((index2 - halfHeightDelta) * width)]
            (lambda _jvr: getattr(_jvr, "setPixels_j5_2", _jvr.setPixels) if type(_jvr).__name__ == "ImageData" else _jvr.setPixels)((originalImmutableImage.getImage()).getImageData())(0, 0, image.getWidth(), newPixelArray, 0)
            return image
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.graphics.opengles.OpenGLUtil import OpenGLUtil
# from org.allbinary.image.opengles.OpenGLESDeviceImageTranslate import OpenGLESDeviceImageTranslate
# from org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
# from org.allbinary.image.opengles.OpenGLESImageExclusionUtil import OpenGLESImageExclusionUtil
# from org.allbinary.image.opengles.OpenGLESImageProperties import OpenGLESImageProperties
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.eclipse.swt.graphics.ImageData import ImageData
# from org.microemu.app.ui.swt.SwtDeviceComponent import SwtDeviceComponent
# from org.microemu.device.swt.PostLoadSwtImmutableImageProcessor import PostLoadSwtImmutableImageProcessor
# from org.microemu.device.swt.PostLoadSwtMutableImageProcessor import PostLoadSwtMutableImageProcessor
# from org.microemu.device.swt.SwtImmutableImage import SwtImmutableImage
# from org.microemu.device.swt.SwtMutableImage import SwtMutableImage


def _ImageCopyUtil_instance():
    return ImageCopyUtil()

lazy_static(ImageCopyUtil, "instance", _ImageCopyUtil_instance)

