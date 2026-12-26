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
# package org.allbinary.logic.communication.http.file.upload

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AbFileUploadFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return AbFileUploadFactory.instance
    

    def __init__(self):
        AbFileUploadFactory._init_fields(self)
    

    # throws Exception
    @java_hints(httpServletRequest="HttpServletRequest")
    def getFileItemStreamList(self, httpServletRequest):
        from ab.org.allbinary.logic.communication.http.file.upload.AbFileUpload import AbFileUpload
        from ab.org.allbinary.logic.communication.http.file.upload.HttpFileUploadUtil import HttpFileUploadUtil
        from ab.org.allbinary.logic.communication.http.file.upload.AbFileItem import AbFileItem
        from ab.java.util.ArrayList import ArrayList
        from ab.java.util.List import List
        from ab.org.allbinary.logic.communication.http.AbFileItemFactory import AbFileItemFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.apache.commons.fileupload.FileItemIterator import FileItemIterator
        from ab.org.apache.commons.fileupload.FileItemStream import FileItemStream
        from ab.org.apache.commons.fileupload.FileItemUtil import FileItemUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            fileUpload = AbFileUpload(AbFileItemFactory())
            iterator = getattr(fileUpload, "getItemIterator_jsig_HttpServletRequest", fileUpload.getItemIterator)(httpServletRequest)
            items = ArrayList()
            while java_predicate(iterator, "hasNext"):
                fileItemStream = iterator.next()
                getattr(HttpFileUploadUtil, "log_j1_1", HttpFileUploadUtil.log)(fileItemStream)
                fileItem = AbFileItem(fileItemStream.getName(), fileItemStream.getFieldName(), FileItemUtil.getInstance().getBytes(fileItemStream))
                items.add(fileItem)
            return items
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPERROR):
                commonStrings = CommonStrings.getInstance()
                self.logUtil.put(commonStrings.EXCEPTION, self, "get()", e)
            raise e
    

    # throws Exception
    @java_hints(httpServletRequest="HttpServletRequest")
    def getFileItemList(self, httpServletRequest):
        from ab.org.allbinary.logic.communication.http.file.upload.AbFileUpload import AbFileUpload
        from ab.java.util.List import List
        from ab.org.allbinary.logic.communication.http.AbFileItemFactory import AbFileItemFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            abFileUpload = AbFileUpload(AbFileItemFactory())
            return (getattr(abFileUpload, "parseRequest_j1_1", abFileUpload.parseRequest) if type(abFileUpload).__name__ == "AbFileUpload" else abFileUpload.parseRequest)(httpServletRequest)
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPERROR):
                self.logUtil.put(commonStrings.EXCEPTION, self, "get()", e)
            raise e
# from java.util.ArrayList import ArrayList
# from java.util.List import List
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.logic.communication.http.AbFileItemFactory import AbFileItemFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.apache.commons.fileupload.FileItemIterator import FileItemIterator
# from org.apache.commons.fileupload.FileItemStream import FileItemStream
# from org.apache.commons.fileupload.FileItemUtil import FileItemUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _AbFileUploadFactory_instance():
    return AbFileUploadFactory()

lazy_static(AbFileUploadFactory, "instance", _AbFileUploadFactory_instance)

