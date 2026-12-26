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
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageCopyUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.imageCreationUtil = ImageCreationUtil.getInstance()
        self.anchor = Anchor.TOP_LEFT
        self.gameFeatureFactory = GameFeatureFactory.getInstance()
        self.features = Features.getInstance()
        self.NO_COPY = "J2ME does not need to copy images after initial loading"
    

    @staticmethod
    def getInstance():
        return ImageCopyUtil.instance
    

    def __init__(self):
        ImageCopyUtil._init_fields(self)
    

    # throws Exception
    @java_hints(originalImage="Image")
    def createImageForRotation(self, originalImage):
        from ab.javax.microedition.lcdui.Image import Image
        return self.createImage(originalImage)
    

    # throws Exception
    @java_hints(originalImage="Image")
    def createImage(self, originalImage):
        from ab.javax.microedition.lcdui.Image import Image
        if not (self.features.isFeature(self.gameFeatureFactory.POST_IMAGE_LOADING_MODIFICATION)):
            self.logUtil.put(self.NO_COPY, self, self.commonStrings.CONSTRUCTOR, Exception())
            return originalImage
        image = self.imageCreationUtil.createImageWH(originalImage.getWidth(), originalImage.getHeight())
        if java_predicate(image, "isMutable"):
            image.getGraphics().drawImage(originalImage, 0, 0, self.anchor)
            return image
        else:
            raise Exception("Not Mutable")
    

    # throws Exception
    @java_hints(originalImage="Image", canvasScale="float", resize="bool")
    def createImageScale(self, originalImage, canvasScale, resize):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.javax.microedition.lcdui.Image import Image
        if not (self.features.isFeature(self.gameFeatureFactory.POST_IMAGE_LOADING_MODIFICATION)):
            self.logUtil.put(self.NO_COPY, self, self.commonStrings.CONSTRUCTOR, Exception())
            return originalImage
        newWidth = int((originalImage.getWidth() * canvasScale))
        newHeight = int((originalImage.getHeight() * canvasScale))
        if resize:
            if newWidth < newHeight:
                newWidth = newHeight
            if newHeight < newWidth:
                newHeight = newWidth
        image = self.imageCreationUtil.createImageWH(newWidth, newHeight)
        if java_predicate(image, "isMutable"):
            halfWidthDelta = java_divide((newWidth - originalImage.getWidth()), 2)
            halfHeightDelta = java_divide((newHeight - originalImage.getHeight()), 2)
            graphics = image.getGraphics()
            graphics.drawImage(originalImage, halfWidthDelta, halfHeightDelta, self.anchor)
            return image
        else:
            raise Exception("Not Mutable")
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.media.image.ImageCreationUtil import ImageCreationUtil


def _ImageCopyUtil_instance():
    return ImageCopyUtil()

lazy_static(ImageCopyUtil, "instance", _ImageCopyUtil_instance)

