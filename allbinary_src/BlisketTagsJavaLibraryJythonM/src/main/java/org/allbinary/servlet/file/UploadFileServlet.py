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
# package org.allbinary.servlet.file

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
# from javax.servlet.http.HttpServlet import HttpServlet


@java_inherited_overloads
class UploadFileServlet(HttpServlet):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("requestHashMap", None)
        vars(self).setdefault("fileName", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "requestHashMap" not in vars(self): self.requestHashMap = None
        if "fileName" not in vars(self): self.fileName = None

    def __init__(self):
        UploadFileServlet._java_defaults(self)
        super(UploadFileServlet, self).__init__()
        UploadFileServlet._init_fields(self)
    

    # throws ServletException, IOException
    @java_hints(request="HttpServletRequest", response="HttpServletResponse")
    def processRequest(self, request, response):
        from ab.java.io.InputStream import InputStream
        from ab.java.util.HashMap import HashMap
        from ab.admin.taghelpers.AuthenticationHelper import AuthenticationHelper
        from ab.admin.taghelpers.AuthenticationHelperFactory import AuthenticationHelperFactory
        from ab.admin.taghelpers.AuthenticationHelperUtil import AuthenticationHelperUtil
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.http.file.upload.FileUploadData import FileUploadData
        from ab.org.allbinary.logic.communication.http.request.MultipartRequestParams import MultipartRequestParams
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.servlet.BlisketServletUtil import BlisketServletUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        isError = False
        inputStream = None
        try:
            BlisketServletUtil.getInstance().init(request)
            self.requestHashMap = MultipartRequestParams(request).toHashMap()
            filePath = self.requestHashMap.get(FileUploadData.getInstance().UPLOAD_TO_FILE_PATH)
            if filePath is None:
                isError = True
                response.sendError(HttpServletResponse.SC_NOT_FOUND)
                return
            hashMap = StdUtil.getInstance().createHashMap()
            authenticationHelper = AuthenticationHelperFactory().getInstance(hashMap, request)
            if java_predicate(authenticationHelper, "isAuthenticated"):
                if AuthenticationHelperUtil.getInstance().isAuthorized(authenticationHelper, filePath):
                    self.saveFile(filePath)
                    response.setContentType("text/plain")
                    response.getOutputStream().write(java_get_bytes("OK!"))
                else:
                    isError = True
                    response.sendError(HttpServletResponse.SC_UNAUTHORIZED, "You are not Authorized")
            else:
                isError = True
                response.sendError(HttpServletResponse.SC_UNAUTHORIZED, "Please Login")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "processRequest()", e)
            isError = True
            response.sendError(HttpServletResponse.SC_NOT_FOUND)
        finally:
            if not (isError):
                StreamUtil.getInstance().close(response.getOutputStream())
            if not (StreamUtil.getInstance().close(inputStream)):
                pass
    

    # throws Exception
    @java_hints(filePath="str")
    def saveFile(self, filePath):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.communication.http.file.upload.FileUploadData import FileUploadData
        from ab.org.allbinary.logic.communication.http.file.upload.HttpFileUploadUtil import HttpFileUploadUtil
        from ab.org.allbinary.logic.communication.http.request.HttpRequestUtil import HttpRequestUtil
        from ab.org.allbinary.logic.io.AbFileOutputStream import AbFileOutputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.apache.commons.fileupload.FileItem import FileItem
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        fileOutputStream = None
        try:
            fileItem = self.requestHashMap.get(FileUploadData.getInstance().FILE_DATA)
            if fileItem is not None and fileItem.getSize() > 1:
                self.fileName = HttpRequestUtil.getInstance().generateFileName(fileItem.getName())
                if filePath.endswith("/") or filePath.endswith("\\"):
                    filePath = (filePath if filePath is not None else "null") + (self.fileName if self.fileName is not None else "null")
                file = AbFile.createAbFile((_js if [_js for _js in (URLGLOBALS.getWebappPath(),)][0] is not None else "null") + (filePath if filePath is not None else "null"))
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                    stringBuffer = StringMaker()
                    stringBuffer.append("Uploaded File: ")
                    stringBuffer.append(self.fileName)
                    stringBuffer.append(" New File: ")
                    stringBuffer.append(file.getPath())
                    self.logUtil.putF(unicode(stringBuffer), self, "saveFile()")
                getattr(HttpFileUploadUtil, "log_j1_2", HttpFileUploadUtil.log)(fileItem)
                byteArray = fileItem.get()
                if java_predicate(file, "isFile"):
                    file.delete()
                    file.createNewFile()
                fileOutputStream = AbFileOutputStream.createFromAbFile(file)
                (getattr(fileOutputStream, "write_j1_1", fileOutputStream.write) if type(fileOutputStream).__name__ == "AbFileOutputStream" else fileOutputStream.write)(byteArray)
        finally:
            if fileOutputStream is not None:
                fileOutputStream.close()
    

    # throws ServletException, IOException
    @java_hints(request="HttpServletRequest", response="HttpServletResponse")
    def doGet(self, request, response):
        self.processRequest(request, response)
    

    # throws ServletException, IOException
    @java_hints(request="HttpServletRequest", response="HttpServletResponse")
    def doPost(self, request, response):
        self.processRequest(request, response)
    

    def getServletInfo(self):
        return "Upload Cloud Files"
# from java.io.IOException import IOException
# from java.io.InputStream import InputStream
# from java.util.HashMap import HashMap
# from javax.servlet.ServletException import ServletException
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.http.HttpServletResponse import HttpServletResponse
# from admin.taghelpers.AuthenticationHelper import AuthenticationHelper
# from admin.taghelpers.AuthenticationHelperFactory import AuthenticationHelperFactory
# from admin.taghelpers.AuthenticationHelperUtil import AuthenticationHelperUtil
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.http.file.upload.FileUploadData import FileUploadData
# from org.allbinary.logic.communication.http.file.upload.HttpFileUploadUtil import HttpFileUploadUtil
# from org.allbinary.logic.communication.http.request.HttpRequestUtil import HttpRequestUtil
# from org.allbinary.logic.communication.http.request.MultipartRequestParams import MultipartRequestParams
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.AbFileOutputStream import AbFileOutputStream
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.servlet.BlisketServletUtil import BlisketServletUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.apache.commons.fileupload.FileItem import FileItem
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


