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
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.image.ImageCacheBase import ImageCacheBase


@java_inherited_overloads
class ImageCache(ImageCacheBase):
    NULL_IMAGE_CACHE = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("systemWrapper", None)
        vars(self).setdefault("tsUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.ABSystemWrapper import ABSystemWrapper
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.systemWrapper = ABSystemWrapper.getInstance()
        self.tsUtil = TsUtil.getInstance()
    

    def __init__(self):
        ImageCache._java_defaults(self)
        super(ImageCache, self).__init__()
        ImageCache._init_fields(self)
    

    # throws Exception
    @java_hints(caller="str", width="int", height="int")
    def get_j3(self, caller, width, height):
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
            if foundIndex == -1:
                foundIndex = self.nextIndex
                self.widths[self.nextIndex] = width
                self.heights[self.nextIndex] = height
                self.nextIndex = self.nextIndex + 1 if self.nextIndex != 2147483647 else -2147483648
            self.listOfList[foundIndex].add(image)
        return image
    

    # throws Exception
    @java_hints(key="object")
    def get_j1(self, key):
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        from ab.org.allbinary.system.Memory import Memory
        resourceUtil = ResourceUtil.getInstance()
        resourceId = resourceUtil.getResourceId(key)
        image = self.getImage(resourceId)
        if image is NullImage.NULL_IMAGE:
            inputStream = None
            try:
                self.logUtil.putF(Memory.getInfo(), self, self.commonStrings.GET)
                image = self.createImage(key, inputStream)
            except Exception as e:
                self.logUtil.put("Exception: Trying Again After GC", self, self.commonStrings.GET, e)
                self.logUtil.putF(unicode(StringMaker().append("InputStream: ").append(unicode(inputStream))), self, self.commonStrings.GET)
                self.tsUtil.gc()
                self.tsUtil.gc()
                self.logUtil.putF(Memory.getInfo(), self, self.commonStrings.GET)
                time.sleep((100) / 1000)
                image = self.createImage(key, inputStream)
            self.hashtable.put(resourceId, image)
        return image

    def get(self, *args):
        implementation = ImageCache.__dict__.get("get_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ImageCache)(*args)
        return super(ImageCache, self).get(*args)
    

    @java_hints(key="object")
    def getIndex(self, key):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.game.gd.resource.GDResources import GDResources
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
    @java_hints(key="object", inputStream="InputStream")
    def createImage(self, key, inputStream):
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.lcdui.Image import Image
        return Image.createImageLater(key, -1, -1)
    _declared_createImage = createImage
    def createImage(self, *args, **kwargs):
        if len(args) + len(kwargs) == 2 and (kwargs or (True and (args[1] is None or any(base.__name__ == "InputStream" for base in type(args[1]).__mro__)))): return ImageCache._declared_createImage(self, *args, **kwargs)
        return super(ImageCache, self).createImage(*args, **kwargs)
    

    def isLazy(self):
        raise RuntimeError()
# from java.io.InputStream import InputStream
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.game.gd.resource.GDResources import GDResources
# from org.allbinary.logic.ABSystemWrapper import ABSystemWrapper
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.system.Memory import Memory


def _ImageCache_NULL_IMAGE_CACHE():
    return ImageCache()

lazy_static(ImageCache, "NULL_IMAGE_CACHE", _ImageCache_NULL_IMAGE_CACHE)

