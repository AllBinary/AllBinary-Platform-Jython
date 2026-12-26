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
# package org.allbinary.media.image.cache

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class BufferedImageInfo(object):

    def _init_fields(self):
        if "width" not in vars(self): self.width = 0
        if "height" not in vars(self): self.height = 0
        if "type_" not in vars(self): self.type_ = 0
    

    @java_hints(width="int", height="int", type_="int")
    def __init__(self, width, height, type_):
        BufferedImageInfo._init_fields(self)
        self.width = width
        self.height = height
        self.type_ = type_
    

    def getWidth(self):
        return self.width
    

    @java_hints(width="int")
    def setWidth(self, width):
        self.width = width
    

    def getHeight(self):
        return self.height
    

    @java_hints(height="int")
    def setHeight(self, height):
        self.height = height
    

    def getType(self):
        return self.type_
    

    @java_hints(type_="int")
    def setType(self, type_):
        self.type_ = type_
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        commonLabels = CommonLabels.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append("BufferedImageInfo -")
        stringBuffer.append(commonLabels.WIDTH_LABEL)
        stringBuffer.appendint(self.getWidth())
        stringBuffer.append(commonLabels.HEIGHT_LABEL)
        stringBuffer.appendint(self.getHeight())
        stringBuffer.append(" Type: ")
        stringBuffer.appendint(self.getType())
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels


