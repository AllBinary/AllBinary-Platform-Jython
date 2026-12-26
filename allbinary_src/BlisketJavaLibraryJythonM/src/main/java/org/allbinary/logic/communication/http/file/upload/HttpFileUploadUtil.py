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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class HttpFileUploadUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return HttpFileUploadUtil.instance
    

    def __init__(self):
        HttpFileUploadUtil._init_fields(self)
    

    # throws Exception
    @java_hints(anyType="object")
    def isValid(self, anyType):
        from ab.org.allbinary.logic.java.anyType.clazz.ClassUtil import ClassUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.apache.commons.fileupload.FileItem import FileItem
        if anyType is not None and not (isinstance(anyType, basestring)):
            if isinstance(anyType, FileItem):
                return True
            else:
                raise Exception("Object Not Instance Of FileItem but is: " + java_str(ClassUtil.viewAll(anyType, CommonSeps.getInstance().NEW_LINE)))
        return False
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(fileItem="FileItemStream")
    def log_j1_1(fileItem):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.apache.commons.fileupload.FileItemStream import FileItemStream
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        logUtil = LogUtil.getInstance()
        stringBuffer = StringMaker()
        commonSeps = CommonSeps.getInstance()
        stringBuffer.append("FileItem Log:")
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append("Content Type:")
        stringBuffer.append(fileItem.getContentType())
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append("Field Name:")
        stringBuffer.append(fileItem.getFieldName())
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append("Name:")
        stringBuffer.append(fileItem.getName())
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append("Size:")
        stringBuffer.append(" Not Calculated Yet")
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTP):
            logUtil.putF(unicode(stringBuffer), HttpFileUploadUtil.getInstance(), "log()")
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(fileItem="FileItem")
    def log_j1_2(fileItem):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.apache.commons.fileupload.FileItem import FileItem
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        logUtil = LogUtil.getInstance()
        stringBuffer = StringMaker()
        commonSeps = CommonSeps.getInstance()
        stringBuffer.append("FileItem Log:")
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append("Content Type:")
        stringBuffer.append(fileItem.getContentType())
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append("Field Name:")
        stringBuffer.append(fileItem.getFieldName())
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append("Name:")
        stringBuffer.append(fileItem.getName())
        stringBuffer.append(commonSeps.NEW_LINE)
        stringBuffer.append("Size:")
        stringBuffer.appendlong(int(fileItem.getSize()))
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            logUtil.putF(unicode(stringBuffer), HttpFileUploadUtil.getInstance(), "log()")

    @staticmethod
    def log(*args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "FileItemStream" for base in type(args[0]).__mro__)):
            return HttpFileUploadUtil.log_j1_1(*args)
        if len(args) == 1:
            return HttpFileUploadUtil.log_j1_2(*args)
        return getattr(HttpFileUploadUtil, "log_j" + unicode(len(args)))(*args)
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.anyType.clazz.ClassUtil import ClassUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.apache.commons.fileupload.FileItem import FileItem
# from org.apache.commons.fileupload.FileItemStream import FileItemStream
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _HttpFileUploadUtil_instance():
    return HttpFileUploadUtil()

lazy_static(HttpFileUploadUtil, "instance", _HttpFileUploadUtil_instance)

