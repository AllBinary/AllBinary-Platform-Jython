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
# package org.allbinary.media.image.io

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.util.cache.CacheableInterface import CacheableInterface


class IIOImageCacheable(CacheableInterface):

    def _init_fields(self):
        if "key" not in vars(self): self.key = None
        if "iioImage" not in vars(self): self.iioImage = None
    

    @java_hints(key="str")
    def __init__(self, key):
        IIOImageCacheable._init_fields(self)
        self.key = key
    

    def getKey(self):
        return self.key
    

    @java_hints(bufferedImage="BufferedImage")
    def setBufferedImage(self, bufferedImage):
        self.setIioImage(IIOImage(bufferedImage, None, None))
    

    def getIioImage(self):
        return self.iioImage
    

    @java_hints(iioImage="IIOImage")
    def setIioImage(self, iioImage):
        self.iioImage = iioImage
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self)))
        stringBuffer.append(" Reusable IIOImage")
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from java.awt.image.BufferedImage import BufferedImage
# from javax.imageio.IIOImage import IIOImage
# from org.allbinary.logic.string.StringMaker import StringMaker


