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
# package org.allbinary.logic.visual.media

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class MediaData(object):
    hashMap = None

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "type_" not in vars(self): self.type_ = None
        if "extension" not in vars(self): self.extension = None
    

    @java_hints(a_Name="str")
    def __init__(self, a_Name):
        from ab.org.allbinary.logic.visual.media.MediaTypeData import MediaTypeData
        MediaData._init_fields(self)
        self.name = a_Name
        self.extension = "." + (self.name if self.name is not None else "null")
        self.type_ = MediaTypeData.getInstance().NOT_RESIZABLE_MEDIA
        MediaData.hashMap.put(a_Name, self)
    

    def getName(self):
        return self.name
    

    def getType(self):
        return self.type_
    

    def getExtension(self):
        return self.extension
    

    @java_hints(mediaData="MediaData")
    def isConvertableTo(self, mediaData):
        from ab.org.allbinary.logic.visual.media.MediaDataFactory import MediaDataFactory
        from ab.org.allbinary.logic.visual.media.MediaDataFactory import MediaDataFactory
        if self is MediaDataFactory.getInstance().GIF and mediaData is MediaDataFactory.getInstance().JPG:
            return True
        return False
    

    def toString(self):
        return self.getName()

    def __str__(self):
        return self.toString()
    

    # throws Exception
    @staticmethod
    @java_hints(a_Name="str")
    def get(a_Name):
        mediaData = MediaData.hashMap.get(a_Name)
        if mediaData is not None:
            return mediaData
        else:
            raise Exception("No Such MediaData")
    

    @staticmethod
    def getDefault():
        from ab.org.allbinary.logic.visual.media.MediaDataFactory import MediaDataFactory
        return MediaDataFactory.getInstance().JPG
    

    @staticmethod
    def toHashMap():
        from ab.java.util.HashMap import HashMap
        return MediaData.hashMap
# from java.util.HashMap import HashMap
# from org.allbinary.logic.StdUtil import StdUtil


def _MediaData_hashMap():
    from ab.java.util.HashMap import HashMap
    from ab.org.allbinary.logic.StdUtil import StdUtil
    return StdUtil.getInstance().createHashMap()

lazy_static(MediaData, "hashMap", _MediaData_hashMap)

