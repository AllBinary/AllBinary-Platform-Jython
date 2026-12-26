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
# package org.allbinary.media.image.comparison

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.media.image.io.ImageIOInterface import ImageIOInterface


class ComparisonImageInputOutput(ImageIOInterface):
    ROOT_NAME = "_Changed_"

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self):
        ComparisonImageInputOutput._init_fields(self)
    

    # throws Exception
    @java_hints(frame="int")
    def save_j1(self, frame):
        from ab.org.allbinary.media.image.comparison.ImageComparisonResultCacheSingleton import ImageComparisonResultCacheSingleton
        from ab.org.allbinary.logic.util.cache.AutomaticCacheInterface import AutomaticCacheInterface
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        if frame > 0:
            imageComparisonResultFrameCacheable = (ImageComparisonResultCacheSingleton.getInstance()).get(frame)
            if imageComparisonResultFrameCacheable is not None:
                imageComparisonResult = imageComparisonResultFrameCacheable.getImageComparisonResult()
                self.save(imageComparisonResult, imageComparisonResultFrameCacheable.getFrame())
            else:
                self.logUtil.putF("Comparison Results Not Available for Output: " + java_str(frame), self, commonStrings.SAVE)
        else:
            self.logUtil.putF("No Comparison Results: for first frame: " + java_str(frame), self, commonStrings.SAVE)
    

    # throws Exception
    @java_hints(imageComparisonResult="ImageComparisonResult", frame="int")
    def save_j2(self, imageComparisonResult, frame):
        from ab.org.allbinary.media.image.comparison.ChangedPixelsUtil import ChangedPixelsUtil
        from ab.org.allbinary.input.automation.ImageOutputData import ImageOutputData
        from ab.org.allbinary.logic.java.number.LongUtil import LongUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.media.MediaDataFactory import MediaDataFactory
        from ab.org.allbinary.media.image.ImagePersistanceUtil import ImagePersistanceUtil
        from ab.org.allbinary.media.image.cache.BufferedImageCacheable import BufferedImageCacheable
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        filePathStringBuffer = StringMaker()
        filePathStringBuffer.append(ImageOutputData.SAVE_PATH)
        filePathStringBuffer.append(LongUtil.fillIn(unicode(frame)))
        filePathStringBuffer.append(ComparisonImageInputOutput.ROOT_NAME)
        filePathStringBuffer1 = StringMaker()
        filePathStringBuffer1.append(unicode(filePathStringBuffer))
        filePathStringBuffer1.append("_1")
        filePathStringBuffer1.append(MediaDataFactory.getInstance().JPG.getExtension())
        filePath1 = unicode(filePathStringBuffer1)
        filePathStringBuffer2 = StringMaker()
        filePathStringBuffer2.append(unicode(filePathStringBuffer))
        filePathStringBuffer2.append("_2")
        filePathStringBuffer2.append(MediaDataFactory.getInstance().JPG.getExtension())
        filePath2 = unicode(filePathStringBuffer2)
        bufferedImageCacheables = ChangedPixelsUtil.generateBufferedImageChacheables(imageComparisonResult)
        self.logUtil.putF("Comparison Image File Path 1: " + (filePath1 if filePath1 is not None else "null"), self, commonStrings.SAVE)
        self.logUtil.putF("Comparison Image File Path 2: " + (filePath2 if filePath2 is not None else "null"), self, commonStrings.SAVE)
        bufferedImageArray = [None] * (2)
        bufferedImageArray[0] = bufferedImageCacheables[0].getBufferedImage()
        bufferedImageArray[1] = bufferedImageCacheables[1].getBufferedImage()
        imagePersistanceUtil = ImagePersistanceUtil.getInstance()
        (getattr(imagePersistanceUtil, "saveWithImageIO_j2_1", imagePersistanceUtil.saveWithImageIO) if type(imagePersistanceUtil).__name__ == "ImagePersistanceUtil" else imagePersistanceUtil.saveWithImageIO)(filePath1, bufferedImageArray[0])
        (getattr(imagePersistanceUtil, "saveWithImageIO_j2_1", imagePersistanceUtil.saveWithImageIO) if type(imagePersistanceUtil).__name__ == "ImagePersistanceUtil" else imagePersistanceUtil.saveWithImageIO)(filePath2, bufferedImageArray[1])

    def save(self, *args):
        implementation = ComparisonImageInputOutput.__dict__.get("save_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ComparisonImageInputOutput)(*args)
        return super(ComparisonImageInputOutput, self).save(*args)
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.input.automation.ImageOutputData import ImageOutputData
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.number.LongUtil import LongUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.util.cache.AutomaticCacheInterface import AutomaticCacheInterface
# from org.allbinary.logic.visual.media.MediaDataFactory import MediaDataFactory
# from org.allbinary.media.image.ImagePersistanceUtil import ImagePersistanceUtil
# from org.allbinary.media.image.cache.BufferedImageCacheable import BufferedImageCacheable
# from org.allbinary.string.CommonStrings import CommonStrings


