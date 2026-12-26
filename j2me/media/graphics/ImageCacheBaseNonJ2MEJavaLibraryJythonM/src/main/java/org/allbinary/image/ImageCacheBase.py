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
# package org.allbinary.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class ImageCacheBase(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.StdUtil import StdUtil
        self.logUtil = LogUtil.getInstance()
        self.imageFactory = ImageFactory.getInstance()
        self.hashtable = StdUtil.getInstance().createHashtable()
        self.SIZE = 128
        self.widths = [0] * (self.SIZE)
        self.heights = [0] * (self.SIZE)
        self.listOfList = [None] * (self.SIZE)
        self.availableListOfList = [None] * (self.SIZE)
        self.volume = 0
        self.nextIndex = 0
    

    def __init__(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        ImageCacheBase._init_fields(self)
        for index in range((_jw if [_jw for _jw in (len(self.listOfList) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            self.listOfList.__setitem__(index, BasicArrayListD())
        for index in range((_jw if [_jw for _jw in (len(self.availableListOfList) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            self.availableListOfList.__setitem__(index, BasicArrayListD())
    

    @java_hints(resourceId="object")
    def getImage(self, resourceId):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullImage import NullImage
        imageCanBeNull = self.hashtable.get(resourceId)
        if imageCanBeNull is None:
            return NullImage.NULL_IMAGE
        return imageCanBeNull
    

    def releaseAll(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        for index in range((_jw if [_jw for _jw in (len(self.listOfList) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            self.availableListOfList[index].clear()
            self.availableListOfList[index].addAllList(self.listOfList[index])
        self.logUtil.putF(unicode(StringMaker().append("ImageCache: ").append(unicode(self))), self, "releaseAll")
    

    @java_hints(width="int", height="int")
    def getIndexWH(self, width, height):
        foundIndex = -1
        size = len(self.widths)
        for index in range(0, size):
            if self.widths[index] == width and self.heights[index] == height:
                foundIndex = index
                return foundIndex
        return foundIndex
    

    @java_hints(foundIndex="int", width="int", height="int")
    def getFromAvailable(self, foundIndex, width, height):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        if foundIndex != -1:
            if self.availableListOfList[foundIndex].size() > 0:
                list_ = self.availableListOfList[foundIndex]
                return list_.removeAt((_jw if [_jw for _jw in (list_.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        return NullImage.NULL_IMAGE
    

    # throws Exception
    @java_hints(caller="str", width="int", height="int")
    def get(self, caller, width, height):
        from ab.javax.microedition.lcdui.Image import Image
        raise RuntimeError()
    

    # throws Exception
    @java_hints(key="object")
    def getWithKey(self, key):
        from ab.javax.microedition.lcdui.Image import Image
        raise RuntimeError()
    

    # throws Exception
    @java_hints(caller="str", width="int", height="int")
    def createImage(self, caller, width, height):
        from ab.javax.microedition.lcdui.Image import Image
        return self.imageFactory.createImage(caller, width, height)
    

    # throws Exception
    @java_hints(key="object", inputStream="InputStream")
    def createImageFromInputStream(self, key, inputStream):
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.lcdui.Image import Image
        return self.imageFactory.createImageFromInputStream(key, inputStream)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        for index in range((_jw if [_jw for _jw in (self.nextIndex - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            width = self.widths[index]
            height = self.heights[index]
            total = self.listOfList[index].size()
            totalAvailable = self.availableListOfList[index].size()
            stringBuffer.append(" w: ")
            stringBuffer.appendint(width)
            stringBuffer.append(" h: ")
            stringBuffer.appendint(height)
            stringBuffer.append(CommonSeps.getInstance().SPACE)
            stringBuffer.append(CommonLabels.getInstance().TOTAL_LABEL)
            stringBuffer.appendint(total)
            stringBuffer.append(" available: ")
            stringBuffer.appendint(totalAvailable)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
    

    def getHashtableP(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return self.hashtable
    

    @java_hints(image="Image")
    def init(self, image):
        from ab.javax.microedition.lcdui.Image import Image
        pass
    

    def initProgress(self):
        pass
# from java.io.InputStream import InputStream
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABHashtable import ABHashtable
from ab.org.allbinary.image.ImageFactory import ImageFactory


