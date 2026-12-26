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
# package org.allbinary.media.image.comparison.motion

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.media.image.io.ImageIOInterface import ImageIOInterface


class MotionRectanglesImageInputOutput(ImageIOInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.NUMBER_OF_IMAGES = 1
    

    def __init__(self):
        MotionRectanglesImageInputOutput._init_fields(self)
    

    # throws Exception
    @java_hints(frame="int")
    def save_j1(self, frame):
        from ab.org.allbinary.media.image.comparison.motion.AllMotionRectanglesResultsCacheSingleton import AllMotionRectanglesResultsCacheSingleton
        from ab.org.allbinary.media.image.comparison.motion.ConsolidatedMotionRectanglesResultsCacheSingleton import ConsolidatedMotionRectanglesResultsCacheSingleton
        from ab.org.allbinary.media.image.comparison.motion.ConstrainedMotionRectanglesResultsCacheSingleton import ConstrainedMotionRectanglesResultsCacheSingleton
        from ab.org.allbinary.logic.util.cache.AutomaticCacheInterface import AutomaticCacheInterface
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        motionRectanglesResultsFrameCacheable = (AllMotionRectanglesResultsCacheSingleton.getInstance()).get(frame)
        if motionRectanglesResultsFrameCacheable is not None:
            motionRectangles = motionRectanglesResultsFrameCacheable.getMotionRectangles()
            self.save(motionRectangles, frame)
            motionRectanglesResultsFrameCacheable = (ConsolidatedMotionRectanglesResultsCacheSingleton.getInstance()).get(frame)
            motionRectangles = motionRectanglesResultsFrameCacheable.getMotionRectangles()
            self.save(motionRectangles, frame)
            motionRectanglesResultsFrameCacheable = (ConstrainedMotionRectanglesResultsCacheSingleton.getInstance()).get(frame)
            motionRectangles = motionRectanglesResultsFrameCacheable.getMotionRectangles()
            self.save(motionRectangles, frame)
        else:
            self.logUtil.putF("No Motion Rectangle Results for Frame: " + java_str(frame), self, commonStrings.SAVE)
    

    # throws Exception
    @java_hints(motionRectangles="MotionRectangles", frame="int")
    def save_j2(self, motionRectangles, frame):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.input.automation.ImageOutputData import ImageOutputData
        from ab.org.allbinary.logic.java.number.LongUtil import LongUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.util.cache.PoolInterface import PoolInterface
        from ab.org.allbinary.logic.visual.media.MediaDataFactory import MediaDataFactory
        from ab.org.allbinary.media.image.ImagePersistanceUtil import ImagePersistanceUtil
        from ab.org.allbinary.media.image.cache.BufferedImageCacheable import BufferedImageCacheable
        from ab.org.allbinary.media.image.cache.BufferedImageInfo import BufferedImageInfo
        from ab.org.allbinary.media.image.cache.BufferedImageInfoFactory import BufferedImageInfoFactory
        from ab.org.allbinary.media.image.cache.BufferedImagePoolSingleton import BufferedImagePoolSingleton
        from ab.org.allbinary.media.image.comparison.ImageComparisonResult import ImageComparisonResult
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        filePathStringBuffer = StringMaker()
        filePathStringBuffer.append(ImageOutputData.SAVE_PATH)
        filePathStringBuffer.append(LongUtil.fillIn(unicode(frame)))
        filePathStringBuffer.append("_")
        filePathStringBuffer.append(motionRectangles.getName())
        filePathStringBuffer1 = StringMaker()
        filePathStringBuffer1.append(unicode(filePathStringBuffer))
        filePathStringBuffer1.append("_1")
        filePathStringBuffer1.append(MediaDataFactory.getInstance().JPG.getExtension())
        filePathStringBuffer2 = StringMaker()
        filePathStringBuffer2.append(unicode(filePathStringBuffer))
        filePathStringBuffer2.append("_2")
        filePathStringBuffer2.append(MediaDataFactory.getInstance().JPG.getExtension())
        filePathStringBuffer3 = StringMaker()
        filePathStringBuffer3.append(unicode(filePathStringBuffer))
        filePathStringBuffer3.append(MediaDataFactory.getInstance().JPG.getExtension())
        self.logUtil.putF("Motion Image File Path 1: " + (_js if [_js for _js in (unicode(filePathStringBuffer1),)][0] is not None else "null"), self, commonStrings.SAVE)
        self.logUtil.putF("Motion Image File Path 2: " + (_js if [_js for _js in (unicode(filePathStringBuffer2),)][0] is not None else "null"), self, commonStrings.SAVE)
        self.logUtil.putF("Motion Image File Path 2: " + (_js if [_js for _js in (unicode(filePathStringBuffer3),)][0] is not None else "null"), self, commonStrings.SAVE)
        bufferedImageCacheables = [None] * (self.NUMBER_OF_IMAGES)
        imageComparisonInfo = motionRectangles.getImageComparisonResult()
        originalBufferedImage = imageComparisonInfo.getBufferedImages()[0]
        bufferedImageInfo = BufferedImageInfoFactory.getInstance(imageComparisonInfo.imageWidth, imageComparisonInfo.imageHeight, originalBufferedImage.getType())
        poolInterface = BufferedImagePoolSingleton.getInstance()
        for index in range(0, self.NUMBER_OF_IMAGES):
            bufferedImageCacheables[index] = poolInterface.remove(bufferedImageInfo)
        bufferedImageCacheables[0].getBufferedImage().setData(imageComparisonInfo.getBufferedImages()[1].getData())
        if self.NUMBER_OF_IMAGES > 1:
            bufferedImageCacheables[1].getBufferedImage().setData(imageComparisonInfo.getBufferedImages()[1].getData())
        bufferedImageGraphicsArray = None
        bufferedImageGraphicsArray = [None] * (self.NUMBER_OF_IMAGES)
        for index in range(0, self.NUMBER_OF_IMAGES):
            bufferedImageGraphicsArray[index] = bufferedImageCacheables[index].getBufferedImage().getGraphics()
        rectangelList = motionRectangles.getVector()
        size = rectangelList.size()
        for index2 in range(0, size):
            motionRectangle = rectangelList.get(index2)
            rectangle = motionRectangle.getRectangle()
            for index in range(0, self.NUMBER_OF_IMAGES):
                bufferedImageGraphicsArray[index].setColor(Color.ORANGE)
                bufferedImageGraphicsArray[index].drawRect(rectangle.x, rectangle.y, rectangle.width, rectangle.height)
        imagePersistanceUtil = ImagePersistanceUtil.getInstance()
        if self.NUMBER_OF_IMAGES > 1:
            (getattr(imagePersistanceUtil, "saveWithImageIO_j2_1", imagePersistanceUtil.saveWithImageIO) if type(imagePersistanceUtil).__name__ == "ImagePersistanceUtil" else imagePersistanceUtil.saveWithImageIO)(unicode(filePathStringBuffer1), bufferedImageCacheables[1].getBufferedImage())
        (getattr(imagePersistanceUtil, "saveWithImageIO_j2_1", imagePersistanceUtil.saveWithImageIO) if type(imagePersistanceUtil).__name__ == "ImagePersistanceUtil" else imagePersistanceUtil.saveWithImageIO)(unicode(filePathStringBuffer2), bufferedImageCacheables[0].getBufferedImage())
        if self.NUMBER_OF_IMAGES > 2:
            (getattr(imagePersistanceUtil, "saveWithImageIO_j2_1", imagePersistanceUtil.saveWithImageIO) if type(imagePersistanceUtil).__name__ == "ImagePersistanceUtil" else imagePersistanceUtil.saveWithImageIO)(unicode(filePathStringBuffer3), bufferedImageCacheables[2].getBufferedImage())

    def save(self, *args):
        implementation = MotionRectanglesImageInputOutput.__dict__.get("save_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, MotionRectanglesImageInputOutput)(*args)
        return super(MotionRectanglesImageInputOutput, self).save(*args)
# from java.awt.Graphics import Graphics
# from java.awt.Rectangle import Rectangle
# from java.awt.Color import Color
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.input.automation.ImageOutputData import ImageOutputData
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.number.LongUtil import LongUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.util.cache.AutomaticCacheInterface import AutomaticCacheInterface
# from org.allbinary.logic.util.cache.PoolInterface import PoolInterface
# from org.allbinary.logic.visual.media.MediaDataFactory import MediaDataFactory
# from org.allbinary.media.image.ImagePersistanceUtil import ImagePersistanceUtil
# from org.allbinary.media.image.cache.BufferedImageCacheable import BufferedImageCacheable
# from org.allbinary.media.image.cache.BufferedImageInfo import BufferedImageInfo
# from org.allbinary.media.image.cache.BufferedImageInfoFactory import BufferedImageInfoFactory
# from org.allbinary.media.image.cache.BufferedImagePoolSingleton import BufferedImagePoolSingleton
# from org.allbinary.media.image.comparison.ImageComparisonResult import ImageComparisonResult
# from org.allbinary.string.CommonStrings import CommonStrings


