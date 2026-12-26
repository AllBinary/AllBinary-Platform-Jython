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
# package org.allbinary.logic.communication.http.request

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.communication.http.request.RequestParams import RequestParams


@java_inherited_overloads
class MultipartRequestParams(RequestParams):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("special", False)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.special = False

    def __init__(self, *args):
        if len(args) == 1:
            MultipartRequestParams.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "HttpServletRequest" for base in type(args[0]).__mro__)):
            MultipartRequestParams._constructor1_1(self, *args)
        else:
            MultipartRequestParams._constructor1_2(self, *args)
    

    @java_hints(request="HttpServletRequest")
    def _constructor1_1(self, request):
        MultipartRequestParams._java_defaults(self)
        super(MultipartRequestParams, self).__init__()
        MultipartRequestParams._init_fields(self)
        self.processMultipartRequest(request)
    

    @java_hints(pageContext="PageContext")
    def _constructor1_2(self, pageContext):
        MultipartRequestParams._java_defaults(self)
        super(MultipartRequestParams, self).__init__()
        MultipartRequestParams._init_fields(self)
        self.processMultipartRequest(pageContext.getRequest())
    

    def setSpecial(self):
        self.special = True
    

    @java_hints(request="HttpServletRequest")
    def processMultipartRequest(self, request):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.List import List
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.http.file.upload.AbFileUploadFactory import AbFileUploadFactory
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.apache.commons.fileupload.FileItem import FileItem
        from ab.org.apache.commons.fileupload.FileUploadBase.InvalidContentTypeException import InvalidContentTypeException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            specialRequest = StdUtil.getInstance().createHashMap()
            multipartRequestList = AbFileUploadFactory.getInstance().getFileItemStreamList(request)
            if multipartRequestList is not None:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                    self.logUtil.putF("FileItem List Size: " + unicode(multipartRequestList.size()), self, "processMultipartRequest()")
                fileItemArray = multipartRequestList.toArray()
                size = len(fileItemArray)
                for index in range(0, size):
                    fileItem = fileItemArray[index]
                    name = fileItem.getName()
                    if StringValidationUtil.getInstance().isEmpty(name):
                        specialRequest.put(fileItem.getFieldName(), fileItem.getString())
                    else:
                        specialRequest.put(fileItem.getFieldName(), fileItem)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                    self.logUtil.putF("Special Request Data: " + (_js if [_js for _js in (unicode(specialRequest),)][0] is not None else "null"), self, "processMultipartRequest()")
                self.setSpecial()
                self.setMap(specialRequest)
        except InvalidContentTypeException as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                self.logUtil.putF("Using Normal RequestParams", self, "processMultipartRequest()")
            java_super_call(super(MultipartRequestParams, self), "setMap", request.getParameterMap())
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUESTERROR):
                self.logUtil.putF("Should Not Occur", self, "processMultipartRequest()")
            java_super_call(super(MultipartRequestParams, self), "setMap", request.getParameterMap())
    

    # throws Exception
    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        if self.special:
            return self.getMap()
        else:
            return java_super_call(super(MultipartRequestParams, self), "toHashMap")
# from java.util.HashMap import HashMap
# from java.util.List import List
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.http.file.upload.AbFileUploadFactory import AbFileUploadFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.apache.commons.fileupload.FileItem import FileItem
# from org.apache.commons.fileupload.FileUploadBase.InvalidContentTypeException import InvalidContentTypeException
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


