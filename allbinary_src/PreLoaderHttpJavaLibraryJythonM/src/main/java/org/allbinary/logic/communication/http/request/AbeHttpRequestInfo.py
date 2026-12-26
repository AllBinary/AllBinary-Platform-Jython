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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int


class AbeHttpRequestInfo(object):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.NAME = "AbeHttpRequestInfo"
        self.abeHttpRequestInfoData = AbeHttpRequestInfoData.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        if "httpUserAgent" not in vars(self): self.httpUserAgent = None
        if "remoteAddress" not in vars(self): self.remoteAddress = None
        if "remoteHost" not in vars(self): self.remoteHost = None
        if "remoteHostByAddr" not in vars(self): self.remoteHostByAddr = None
        if "remotePort" not in vars(self): self.remotePort = None
        if "requestedFilePath" not in vars(self): self.requestedFilePath = None

    def __init__(self, *args):
        if len(args) == 1:
            AbeHttpRequestInfo.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "HashMap" for base in type(args[0]).__mro__)):
            AbeHttpRequestInfo._constructor1_1(self, *args)
        else:
            AbeHttpRequestInfo._constructor1_2(self, *args)
    

    @java_hints(hashMap="HashMap")
    def _constructor1_1(self, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        AbeHttpRequestInfo._init_fields(self)
        stringUtil = StringUtil.getInstance()
        self.httpUserAgent = stringUtil.getNonNull(hashMap.get(self.abeHttpRequestInfoData.HTTP_USER_AGENT))
        self.remoteAddress = stringUtil.getNonNull(hashMap.get(self.abeHttpRequestInfoData.REMOTE_ADDRESS))
        self.remoteHost = stringUtil.getNonNull(hashMap.get(self.abeHttpRequestInfoData.REMOTE_HOST))
        self.remoteHostByAddr = stringUtil.getNonNull(hashMap.get(self.abeHttpRequestInfoData.REMOTE_HOST_BY_ADDRESS))
        self.remotePort = stringUtil.getNonNull(hashMap.get(self.abeHttpRequestInfoData.REMOTE_PORT))
        self.requestedFilePath = stringUtil.getNonNull(hashMap.get(self.abeHttpRequestInfoData.REQUEST_FILE_PATH))
    

    @java_hints(httpServletRequest="HttpServletRequest")
    def _constructor1_2(self, httpServletRequest):
        from ab.java.util.Enumeration import Enumeration
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        AbeHttpRequestInfo._init_fields(self)
        stringUtil = StringUtil.getInstance()
        self.httpUserAgent = stringUtil.EMPTY_STRING
        enumuration = httpServletRequest.getHeaderNames()
        while java_predicate(enumuration, "hasMoreElements"):
            key = enumuration.nextElement()
            value = httpServletRequest.getHeader(key)
            if key.find("user") >= 0:
                self.httpUserAgent = "key: " + (key if key is not None else "null") + " value: " + (value if value is not None else "null")
        self.remoteHostByAddr = stringUtil.EMPTY_STRING
        self.remoteAddress = httpServletRequest.getRemoteAddr()
        self.remoteHost = httpServletRequest.getRemoteHost()
        self.requestedFilePath = httpServletRequest.getServletPath()
        self.remotePort = java_str(httpServletRequest.getRemotePort())
    

    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(self.abeHttpRequestInfoData.HTTP_USER_AGENT, self.httpUserAgent)
        hashMap.put(self.abeHttpRequestInfoData.REMOTE_ADDRESS, self.remoteAddress)
        hashMap.put(self.abeHttpRequestInfoData.REMOTE_HOST, self.remoteHost)
        hashMap.put(self.abeHttpRequestInfoData.REMOTE_HOST_BY_ADDRESS, self.remoteHostByAddr)
        hashMap.put(self.abeHttpRequestInfoData.REMOTE_PORT, self.remotePort)
        hashMap.put(self.abeHttpRequestInfoData.REQUEST_FILE_PATH, self.requestedFilePath)
        return hashMap
    

    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        vector = BasicArrayListD()
        vector.add(self.httpUserAgent)
        vector.add(self.remoteAddress)
        vector.add(self.remoteHost)
        vector.add(self.remoteHostByAddr)
        vector.add(self.remotePort)
        vector.add(self.requestedFilePath)
        return vector
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        return unicode(StringMaker().append(self.NAME).append(self.commonSeps.COLON_SEP).append(self.abeHttpRequestInfoData.HTTP_USER_AGENT).append(self.commonSeps.COLON_SEP).append(self.httpUserAgent).append(self.commonSeps.SPACE).append(self.abeHttpRequestInfoData.REMOTE_ADDRESS).append(self.commonSeps.COLON_SEP).append(self.remoteAddress).append(self.commonSeps.SPACE).append(self.abeHttpRequestInfoData.REMOTE_HOST).append(self.commonSeps.COLON_SEP).append(self.remoteHost).append(self.commonSeps.SPACE).append(self.abeHttpRequestInfoData.REMOTE_HOST_BY_ADDRESS).append(self.commonSeps.COLON_SEP).append(self.remoteHostByAddr).append(self.commonSeps.SPACE).append(self.abeHttpRequestInfoData.REMOTE_PORT).append(self.commonSeps.COLON_SEP).append(self.remotePort).append(self.commonSeps.SPACE).append(self.abeHttpRequestInfoData.REQUEST_FILE_PATH).append(self.commonSeps.COLON_SEP).append(self.requestedFilePath))

    def __str__(self):
        return self.toString()
# from java.util.Enumeration import Enumeration
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps
from ab.org.allbinary.logic.communication.http.request.AbeHttpRequestInfoData import AbeHttpRequestInfoData


