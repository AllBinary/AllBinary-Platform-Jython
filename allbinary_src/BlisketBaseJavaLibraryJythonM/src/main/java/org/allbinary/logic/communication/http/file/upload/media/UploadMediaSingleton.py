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
# package org.allbinary.logic.communication.http.file.upload.media

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class UploadMediaSingleton(object):
    CLASS_LOCK_OBJECT = None
    uploadMedia = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "readerFileTypesHashMap" not in vars(self): self.readerFileTypesHashMap = None
        if "writerFileTypesHashMap" not in vars(self): self.writerFileTypesHashMap = None
    

    def __init__(self):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.media.MediaData import MediaData
        from ab.org.allbinary.logic.visual.media.MediaIOUtil import MediaIOUtil
        from ab.org.allbinary.logic.visual.media.MediaTypeData import MediaTypeData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        UploadMediaSingleton._init_fields(self)
        self.readerFileTypesHashMap = StdUtil.getInstance().createHashMap()
        self.writerFileTypesHashMap = StdUtil.getInstance().createHashMap()
        hashMap = MediaData.toHashMap()
        set = hashMap.keySet()
        mediaDataNameArray = set.toArray()
        size = len(mediaDataNameArray)
        for index in range(0, size):
            mediaDataName = mediaDataNameArray[index]
            mediaData = hashMap.get(mediaDataName)
            self.readerFileTypesHashMap.put(mediaData.getName(), mediaData.getType())
        mediaIOUtil = MediaIOUtil.getInstance()
        RESIZABLE_MEDIA = MediaTypeData.getInstance().RESIZABLE_MEDIA
        readerFileTypes = mediaIOUtil.getReaderFormatNames()
        for index in range(0, len(readerFileTypes)):
            self.readerFileTypesHashMap.put(readerFileTypes[index], RESIZABLE_MEDIA)
        writerFileTypes = mediaIOUtil.getWriterFormatNames()
        for index in range(0, len(writerFileTypes)):
            self.writerFileTypesHashMap.put(writerFileTypes[index], RESIZABLE_MEDIA)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            stringBuffer = StringMaker()
            stringBuffer.append("Supported Media Readers: ")
            stringBuffer.append(unicode(self.readerFileTypesHashMap))
            stringBuffer.append(" Writers: ")
            stringBuffer.append(unicode(self.writerFileTypesHashMap))
            self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.CONSTRUCTOR)
    

    @staticmethod
    def getInstance():
        with java_monitor(UploadMediaSingleton.CLASS_LOCK_OBJECT):
            if UploadMediaSingleton.uploadMedia is None:
                UploadMediaSingleton.uploadMedia = UploadMediaSingleton()
            return UploadMediaSingleton.uploadMedia
    

    @java_hints(mediaFileType="str")
    def isReaderSupported(self, mediaFileType):
        return self.readerFileTypesHashMap.containsKey(mediaFileType)
    

    @java_hints(mediaFileType="str")
    def isWriterSupported(self, mediaFileType):
        return self.readerFileTypesHashMap.containsKey(mediaFileType)
    

    @java_hints(mediaFileType="str")
    def isSupported(self, mediaFileType):
        return self.isReaderSupported(mediaFileType) and self.isWriterSupported(mediaFileType)
    

    @java_hints(mediaFileType="str", aMediaType="str")
    def isMedia_j2(self, mediaFileType, aMediaType):
        return self.isReaderMedia(mediaFileType, aMediaType) and self.isWriterMedia(mediaFileType, aMediaType)
    

    @java_hints(mediaFileType="str", aMediaType="str")
    def isReaderMedia(self, mediaFileType, aMediaType):
        return self.isMedia(mediaFileType, aMediaType, self.readerFileTypesHashMap)
    

    @java_hints(mediaFileType="str", aMediaType="str")
    def isWriterMedia(self, mediaFileType, aMediaType):
        return self.isMedia(mediaFileType, aMediaType, self.writerFileTypesHashMap)
    

    @java_hints(mediaFileType="str", aMediaType="str", hashMap="HashMap")
    def isMedia_j3(self, mediaFileType, aMediaType, hashMap):
        from ab.java.util.HashMap import HashMap
        if hashMap.containsKey(mediaFileType):
            mediaType = hashMap.get(mediaFileType)
            if java_compare_to(mediaType, aMediaType) == 0:
                return True
            else:
                return False
        else:
            return False

    def isMedia(self, *args):
        implementation = UploadMediaSingleton.__dict__.get("isMedia_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, UploadMediaSingleton)(*args)
        return super(UploadMediaSingleton, self).isMedia(*args)
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.visual.media.MediaData import MediaData
# from org.allbinary.logic.visual.media.MediaIOUtil import MediaIOUtil
# from org.allbinary.logic.visual.media.MediaTypeData import MediaTypeData
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from org.allbinary.thread.SynchObject import SynchObject


def _UploadMediaSingleton_CLASS_LOCK_OBJECT():
    from ab.org.allbinary.thread.SynchObject import SynchObject
    return SynchObject()

lazy_static(UploadMediaSingleton, "CLASS_LOCK_OBJECT", _UploadMediaSingleton_CLASS_LOCK_OBJECT)

