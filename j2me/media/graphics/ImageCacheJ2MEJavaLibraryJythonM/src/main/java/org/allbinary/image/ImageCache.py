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

import time
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.image.ImageCacheBase import ImageCacheBase


@java_inherited_overloads
class ImageCache(ImageCacheBase):
    NULL_IMAGE_CACHE = None
    def _java_defaults(self):
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("tsUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        self.tsUtil = TsUtil.getInstance()
    

    def __init__(self):
        ImageCache._java_defaults(self)
        super(ImageCache, self).__init__()
        ImageCache._init_fields(self)
    

    @java_hints(renderer="object")
    def addListener(self, renderer):
        pass
    

    @java_hints(key="object")
    def getIndex(self, key):
        from ab.org.allbinary.game.gd.resource.GDResources import GDResources
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        gdResources = GDResources.getInstance()
        resourceStringArray = gdResources.resourceStringArray
        size = len(resourceStringArray)
        for index in range(0, size):
            if resourceStringArray[index] == key:
                return index
        self.logUtil.putF(unicode(StringMaker().append("unable to find key: ").append(StringUtil.getInstance().toString(key))), self, self.commonStrings.RUN)
        raise RuntimeError()
    

    # throws Exception
    @java_hints(caller="str", width="int", height="int")
    def get(self, caller, width, height):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullImage import NullImage
        foundIndex = self.getIndexWH(width, height)
        image = self.getFromAvailable(foundIndex, width, height)
        if image is NullImage.NULL_IMAGE:
            self.volume = (_jw if [_jw for _jw in (self.volume + width * height,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if self.volume > 32000:
                self.tsUtil.gc()
                self.volume = 0
            image = self.createImage(caller, width, height)
            widths = self.widths
            if self.nextIndex > (_jw if [_jw for _jw in (len(widths) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
                if foundIndex == -1:
                    foundIndex = self.nextIndex
                    widths[self.nextIndex] = width
                    self.heights[self.nextIndex] = height
                    self.nextIndex = self.nextIndex + 1 if self.nextIndex != 2147483647 else -2147483648
                self.listOfList[foundIndex].add(image)
        return image
    

    # throws Exception
    @java_hints(key="object")
    def getWithKey(self, key):
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.system.Memory import Memory
        image = self.getImage(key)
        if image is NullImage.NULL_IMAGE:
            resourceUtil = ResourceUtil.getInstance()
            resourceInputStream = resourceUtil.getResourceAsStream(key)
            if resourceInputStream is None:
                raise RuntimeError(unicode(StringMaker().append("Image resource is not available for key: ").append(StringUtil.getInstance().toString(key))))
            try:
                image = self.createImageFromInputStream(key, resourceInputStream)
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                self.logUtil.put("Exception: Trying Again After GC", self, self.commonStrings.GET, e)
                self.logUtil.putF(unicode(StringMaker().append("InputStream: ").append(StringUtil.getInstance().toString(resourceInputStream))), self, self.commonStrings.GET)
                self.tsUtil.gc()
                self.tsUtil.gc()
                self.logUtil.putF(Memory.getInfo(), self, self.commonStrings.GET)
                time.sleep((100) / 1000)
                image = self.createImageFromInputStream(key, resourceInputStream)
            if java_predicate(J2MEUtil, "isHTML"):
                pass
            else:
                resourceInputStream.close()
            self.hashtable.put(key, image)
        return image
    

    # throws Exception
    def loadImageForAnimation(self):
        pass
    

    def progressEnded(self):
        pass
    

    def runTask(self):
        pass
    

    def isLazy(self):
        return False
# from java.io.InputStream import InputStream
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.game.gd.resource.GDResources import GDResources
# from org.allbinary.logic.ABSystemWrapper import ABSystemWrapper
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.system.Memory import Memory


def _ImageCache_NULL_IMAGE_CACHE():
    return ImageCache()

lazy_static(ImageCache, "NULL_IMAGE_CACHE", _ImageCache_NULL_IMAGE_CACHE)

