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
class DownloadFileServlet(HttpServlet):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("DOWNLOAD", None)
        vars(self).setdefault("DEFAULT_BUFFER_SIZE", 0)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.DOWNLOAD = "download"
        self.DEFAULT_BUFFER_SIZE = 16384

    def __init__(self):
        DownloadFileServlet._java_defaults(self)
        super(DownloadFileServlet, self).__init__()
        DownloadFileServlet._init_fields(self)
    

    # throws ServletException, IOException
    @java_hints(request="HttpServletRequest", response="HttpServletResponse")
    def processRequest(self, request, response):
        from ab.java.io.InputStream import InputStream
        from ab.java.util.HashMap import HashMap
        from ab.admin.taghelpers.AuthenticationHelper import AuthenticationHelper
        from ab.admin.taghelpers.AuthenticationHelperFactory import AuthenticationHelperFactory
        from ab.admin.taghelpers.AuthenticationHelperUtil import AuthenticationHelperUtil
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.io.CloudStreamUtil import CloudStreamUtil
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.servlet.BlisketServletUtil import BlisketServletUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        inputStream = None
        try:
            BlisketServletUtil.getInstance().init(request)
            requestPath = request.getRequestURI()
            if requestPath is None:
                response.sendError(HttpServletResponse.SC_NOT_FOUND)
                return
            beginIndex = requestPath.find(self.DOWNLOAD)
            filePath = StringUtil.getInstance().EMPTY_STRING
            if beginIndex >= 0:
                filePath = java_substring(requestPath, (_jw if [_jw for _jw in (beginIndex + len(self.DOWNLOAD),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            else:
                response.sendError(HttpServletResponse.SC_NOT_FOUND)
            file = AbFile.createAbFile((_js if [_js for _js in (URLGLOBALS.getWebappPath(),)][0] is not None else "null") + (filePath if filePath is not None else "null"))
            if not (file.exists()):
                response.sendError(HttpServletResponse.SC_NOT_FOUND)
                return
            hashMap = StdUtil.getInstance().createHashMap()
            authenticationHelper = AuthenticationHelperFactory().getInstance(hashMap, request)
            if java_predicate(authenticationHelper, "isAuthenticated"):
                if AuthenticationHelperUtil.getInstance().isAuthorized(authenticationHelper, filePath):
                    inputStream = CloudStreamUtil.getInstance().getFile(file)
                    contentType = self.getServletContext().getMimeType(file.getName())
                    if contentType is None:
                        contentType = "application/octet-stream"
                    response.reset()
                    response.setBufferSize(self.DEFAULT_BUFFER_SIZE)
                    response.setContentType(contentType)
                    response.setHeader("Content-Length", unicode(file.length()))
                    stringBuffer = StringMaker()
                    stringBuffer.append("attachment; filename=\"")
                    stringBuffer.append(file.getName())
                    stringBuffer.append(CommonSeps.getInstance().QUOTE)
                    response.setHeader("Content-Disposition", unicode(stringBuffer))
                    StreamUtil.getInstance().get(inputStream, response.getOutputStream(), [0] * (16348))
                else:
                    response.sendError(HttpServletResponse.SC_UNAUTHORIZED, "You are not Authorized")
            else:
                response.sendError(HttpServletResponse.SC_UNAUTHORIZED, "Please Login")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "processRequest()", e)
            response.sendError(HttpServletResponse.SC_NOT_FOUND)
        finally:
            StreamUtil.getInstance().close(response.getOutputStream())
            if not (StreamUtil.getInstance().close(inputStream)):
                pass
    

    # throws ServletException, IOException
    @java_hints(request="HttpServletRequest", response="HttpServletResponse")
    def doGet(self, request, response):
        self.processRequest(request, response)
    

    # throws ServletException, IOException
    @java_hints(request="HttpServletRequest", response="HttpServletResponse")
    def doPost(self, request, response):
        self.processRequest(request, response)
    

    def getServletInfo(self):
        return "Serves Up Cloud Files"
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
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.CloudStreamUtil import CloudStreamUtil
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.servlet.BlisketServletUtil import BlisketServletUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


