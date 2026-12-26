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

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import sys


class ChangedPixelsUtil(object):
    START_X = 0
    START_Y = 0
    OFFSET = 0
    SCAN_SIZE = 0
    CLEAR_INT_ARRAY = [0] * (1800 * 1600)
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    @java_hints(imageComparisonInfo="ImageComparisonResult")
    def generateBufferedImageChacheables(imageComparisonInfo):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.util.cache.PoolInterface import PoolInterface
        from ab.org.allbinary.media.image.cache.BufferedImageCacheable import BufferedImageCacheable
        from ab.org.allbinary.media.image.cache.BufferedImageInfo import BufferedImageInfo
        from ab.org.allbinary.media.image.cache.BufferedImageInfoFactory import BufferedImageInfoFactory
        from ab.org.allbinary.media.image.cache.BufferedImagePoolSingleton import BufferedImagePoolSingleton
        from ab.org.allbinary.media.image.comparison.pixel.PixelDelta import PixelDelta
        bufferedImageCacheables = None
        originalBufferedImage = imageComparisonInfo.getBufferedImages()[0]
        bufferedImageCacheables = [None] * (2)
        bufferedImageInfo = BufferedImageInfoFactory.getInstance(imageComparisonInfo.imageWidth, imageComparisonInfo.imageHeight, originalBufferedImage.getType())
        poolInterface = BufferedImagePoolSingleton.getInstance()
        for index in range(0, len(bufferedImageCacheables)):
            bufferedImageCacheable = poolInterface.remove(bufferedImageInfo)
            bufferedImageCacheables[index] = bufferedImageCacheable
            bufferedImageCacheables[index].getBufferedImage().setRGB(ChangedPixelsUtil.START_X, ChangedPixelsUtil.START_Y, bufferedImageInfo.getWidth(), bufferedImageInfo.getHeight(), ChangedPixelsUtil.CLEAR_INT_ARRAY, ChangedPixelsUtil.OFFSET, ChangedPixelsUtil.SCAN_SIZE)
        vector = imageComparisonInfo.getNonMatchingPixelVector()
        size = vector.size()
        for index in range(0, size):
            pixelDelta = vector.get(index)
            if pixelDelta.getColorDelta() is None:
                print("ColorDelta", end="")
                __import__("ab.java.lang.System", fromlist=["System"]).System.exit(0)
            bufferedImageCacheables[0].getBufferedImage().setRGB(pixelDelta.getPoint().getX(), pixelDelta.getPoint().getY(), pixelDelta.getColorDelta().getRgb1())
            bufferedImageCacheables[1].getBufferedImage().setRGB(pixelDelta.getPoint().getX(), pixelDelta.getPoint().getY(), pixelDelta.getColorDelta().getRgb2())
        return bufferedImageCacheables
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.util.cache.PoolInterface import PoolInterface
# from org.allbinary.media.image.cache.BufferedImageCacheable import BufferedImageCacheable
# from org.allbinary.media.image.cache.BufferedImageInfo import BufferedImageInfo
# from org.allbinary.media.image.cache.BufferedImageInfoFactory import BufferedImageInfoFactory
# from org.allbinary.media.image.cache.BufferedImagePoolSingleton import BufferedImagePoolSingleton
# from org.allbinary.media.image.comparison.pixel.PixelDelta import PixelDelta


