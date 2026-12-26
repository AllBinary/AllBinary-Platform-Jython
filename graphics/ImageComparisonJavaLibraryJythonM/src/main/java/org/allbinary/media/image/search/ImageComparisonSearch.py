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
# package org.allbinary.media.image.search

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class ImageComparisonSearch(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "isSameHeight" not in vars(self): self.isSameHeight = False
        if "isSameWidth" not in vars(self): self.isSameWidth = False
        if "pixelsThatMatch" not in vars(self): self.pixelsThatMatch = 0
        if "pixelsIgnored" not in vars(self): self.pixelsIgnored = 0
        if "imageHeight" not in vars(self): self.imageHeight = 0
        if "imageWidth" not in vars(self): self.imageWidth = 0
        if "tolerance" not in vars(self): self.tolerance = 0
        if "nonMatchingPixelVector" not in vars(self): self.nonMatchingPixelVector = None
        if "bufferedImages" not in vars(self): self.bufferedImages = None
        self.matchingPercent = float(-1)
    

    @java_hints(bufferedImage="BufferedImage", bufferedImage2="BufferedImage", tolerance="int")
    def __init__(self, bufferedImage, bufferedImage2, tolerance):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.media.image.ImageUtil import ImageUtil
        ImageComparisonSearch._init_fields(self)
        self.nonMatchingPixelVector = BasicArrayListD()
        self.setBufferedImages([None] * (2))
        self.getBufferedImages()[0] = bufferedImage
        self.getBufferedImages()[1] = bufferedImage2
        self.imageHeight = bufferedImage.getHeight()
        self.imageWidth = bufferedImage.getWidth()
        if bufferedImage.getHeight() != bufferedImage2.getHeight():
            self.isSameHeight = False
            if self.imageHeight > bufferedImage2.getHeight():
                self.imageHeight = bufferedImage2.getHeight()
        else:
            self.isSameHeight = True
        if bufferedImage.getWidth() != bufferedImage2.getWidth():
            self.isSameWidth = False
            if self.imageWidth > bufferedImage2.getWidth():
                self.imageWidth = bufferedImage2.getWidth()
        else:
            self.isSameWidth = True
        if not (self.isSameWidth) or not (self.isSameHeight):
            imageUtil = ImageUtil.getInstance()
            self.logUtil.putF("Images were not the same size? Most likely a resolution change.", self, self.commonStrings.CONSTRUCTOR)
            self.logUtil.putF("1: " + (_js if [_js for _js in (imageUtil.toString(bufferedImage),)][0] is not None else "null"), self, self.commonStrings.CONSTRUCTOR)
            self.logUtil.putF("2: " + (_js if [_js for _js in (imageUtil.toString(bufferedImage2),)][0] is not None else "null"), self, self.commonStrings.CONSTRUCTOR)
    

    def getMatchingPercent(self):
        if self.matchingPercent == float(-1):
            self.matchingPercent = java_fdiv(float(self.pixelsThatMatch), float(((_jw if [_jw for _jw in (self.imageWidth * self.imageHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))))
        return self.matchingPercent
    

    @java_hints(pixel="PixelDelta")
    def add(self, pixel):
        from ab.org.allbinary.media.image.comparison.pixel.PixelDelta import PixelDelta
        self.nonMatchingPixelVector.add(pixel)
    

    def getNonMatchingPixelVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.nonMatchingPixelVector
    

    def toString(self):
        return "ImageComparisonInfo: " + " Number Of Matching Pixels: " + unicode(self.pixelsThatMatch) + "\nNumber Of Non-Matching Pixels: " + unicode(self.getNonMatchingPixelVector().size()) + "\nNumber Of Pixels Ignored: " + unicode(self.pixelsIgnored) + "\nMatching Percentage: " + java_float_str(self.getMatchingPercent())

    def __str__(self):
        return self.toString()
    

    def getBufferedImages(self):
        return self.bufferedImages
    

    @java_hints(bufferedImages="list[BufferedImage]")
    def setBufferedImages(self, bufferedImages):
        self.bufferedImages = bufferedImages
    

    def getTolerance(self):
        return self.tolerance
    

    @java_hints(tolerance="int")
    def setTolerance(self, tolerance):
        self.tolerance = tolerance
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.media.image.ImageUtil import ImageUtil
# from org.allbinary.media.image.comparison.pixel.PixelDelta import PixelDelta
# from org.allbinary.string.CommonStrings import CommonStrings


