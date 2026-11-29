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
# package org.allbinary.input.media.image.capture

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.media.image.io.ImageIOInterface import ImageIOInterface


class CapturedImageInputOutput(ImageIOInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self):
        CapturedImageInputOutput._init_fields(self)
    

    # throws Exception
    def save_j1(self, frame):
        from ab.org.allbinary.input.media.image.capture.CapturedBufferedImagesCacheSingleton import CapturedBufferedImagesCacheSingleton
        from ab.org.allbinary.logic.util.cache.AutomaticCacheInterface import AutomaticCacheInterface
        from ab.org.allbinary.media.image.cache.BufferedImageFrameCacheable import BufferedImageFrameCacheable
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        capturedBufferedImageCacheable = ((CapturedBufferedImagesCacheSingleton.getInstance()).get(frame))
        self.logUtil.putF(("Saving: " + unicode(capturedBufferedImageCacheable)), self, commonStrings.SAVE)
        self.save(capturedBufferedImageCacheable.getBufferedImage(), frame)
    

    def save_j2(self, bufferedImage, frame):
        from ab.org.allbinary.input.automation.ImageOutputData import ImageOutputData
        from ab.org.allbinary.logic.java.number.LongUtil import LongUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.media.MediaDataFactory import MediaDataFactory
        from ab.org.allbinary.media.image.ImagePersistanceUtil import ImagePersistanceUtil
        from ab.org.allbinary.media.image.ImageUtil import ImageUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        imageUtil = ImageUtil.getInstance()
        filePathStringBuffer = StringMaker()
        filePathStringBuffer.append(ImageOutputData.SAVE_PATH)
        filePathStringBuffer.append(LongUtil.fillIn(unicode(frame)))
        filePathStringBuffer.append(MediaDataFactory.getInstance().JPG.getExtension())
        filePath = unicode(filePathStringBuffer)
        self.logUtil.putF(("Image File Path: " + filePath + imageUtil.toString(bufferedImage)), self, commonStrings.SAVE)
        imagePersistanceUtil = ImagePersistanceUtil.getInstance()
        imagePersistanceUtil.saveWithImageIO(filePath, bufferedImage)

    def save(self, *args):
        implementation = CapturedImageInputOutput.__dict__.get("save_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, CapturedImageInputOutput)(*args)
        return super(CapturedImageInputOutput, self).save(*args)
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.input.automation.ImageOutputData import ImageOutputData
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.number.LongUtil import LongUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.util.cache.AutomaticCacheInterface import AutomaticCacheInterface
# from org.allbinary.logic.visual.media.MediaDataFactory import MediaDataFactory
# from org.allbinary.media.image.ImagePersistanceUtil import ImagePersistanceUtil
# from org.allbinary.media.image.ImageUtil import ImageUtil
# from org.allbinary.media.image.cache.BufferedImageFrameCacheable import BufferedImageFrameCacheable
# from org.allbinary.string.CommonStrings import CommonStrings


