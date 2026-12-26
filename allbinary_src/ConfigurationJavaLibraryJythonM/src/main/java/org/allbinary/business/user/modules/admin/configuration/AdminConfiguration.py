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
# package org.allbinary.business.user.modules.admin.configuration

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.org.allbinary.business.user.modules.admin.configuration.AdminConfigurationInterface import AdminConfigurationInterface


class AdminConfiguration(AdminConfigurationInterface):
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.thread.SynchObject import SynchObject
        self.lockObject = SynchObject()
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "contextConfigurationInterface" not in vars(self): self.contextConfigurationInterface = None

    def __init__(self, *args):
        if len(args) == 0:
            AdminConfiguration._constructor0(self, *args)
        elif len(args) == 1:
            AdminConfiguration.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "HttpServletRequest" for base in type(args[0]).__mro__)):
            AdminConfiguration._constructor1_1(self, *args)
        else:
            AdminConfiguration._constructor1_2(self, *args)
    

    def _constructor0(self):
        from ab.org.allbinary.business.user.modules.admin.configuration.AdminConfigurationData import AdminConfigurationData
        from ab.org.allbinary.business.context.configuration.ContextConfigurationInterfaceFactory import ContextConfigurationInterfaceFactory
        AdminConfiguration._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.contextConfigurationInterface = ContextConfigurationInterfaceFactory.getInstance().getInstance(AdminConfigurationData.CONTEXTNAME)
    

    @java_hints(request="HttpServletRequest")
    def _constructor1_1(self, request):
        from ab.org.allbinary.logic.communication.http.request.RequestParams import RequestParams
        AdminConfiguration._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.getFormData(RequestParams(request).toHashMap())
    

    @java_hints(storeHashMap="HashMap")
    def _constructor1_2(self, storeHashMap):
        from ab.java.util.HashMap import HashMap
        AdminConfiguration._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.getFormData(storeHashMap)
    

    # throws Exception
    @java_hints(storeHashMap="HashMap")
    def getFormData(self, storeHashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.configuration.ContextConfiguration import ContextConfiguration
        from ab.org.allbinary.business.context.configuration.ContextConfigurationInterface import ContextConfigurationInterface
        self.logUtil.putF(self.commonStrings.START, self, "getFormData")
        self.setContextConfigurationInterface(ContextConfiguration(storeHashMap))
    

    # throws Exception
    def write(self):
        from ab.org.allbinary.business.user.modules.admin.configuration.AdminConfigurationData import AdminConfigurationData
        from ab.org.allbinary.business.context.configuration.ContextConfigurationData import ContextConfigurationData
        from ab.org.allbinary.business.context.configuration.ContextConfigurationDomDocumentMapping import ContextConfigurationDomDocumentMapping
        from ab.org.allbinary.business.context.configuration.ContextConfigurationPathUtil import ContextConfigurationPathUtil
        from ab.org.allbinary.logic.control.crypt.file.CryptFileWriter import CryptFileWriter
        with java_monitor(self.lockObject):
            contextConfigurationDomDocumentMapping = ContextConfigurationDomDocumentMapping(self.getContextConfigurationInterface())
            cryptFileWriter = CryptFileWriter(ContextConfigurationData.getInstance().UNCRYPTED_EXTENSION, ContextConfigurationData.getInstance().ENCRYPTED_EXTENSION)
            cryptFileWriter.write(ContextConfigurationPathUtil.getAbPath(AdminConfigurationData.CONTEXTNAME), contextConfigurationDomDocumentMapping.toXmlDoc())
    

    def getContextConfigurationInterface(self):
        from ab.org.allbinary.business.context.configuration.ContextConfigurationInterface import ContextConfigurationInterface
        return self.contextConfigurationInterface
    

    @java_hints(contextConfigurationInterface="ContextConfigurationInterface")
    def setContextConfigurationInterface(self, contextConfigurationInterface):
        from ab.org.allbinary.business.context.configuration.ContextConfigurationInterface import ContextConfigurationInterface
        self.contextConfigurationInterface = contextConfigurationInterface
# from java.util.HashMap import HashMap
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.business.context.configuration.ContextConfiguration import ContextConfiguration
# from org.allbinary.business.context.configuration.ContextConfigurationData import ContextConfigurationData
# from org.allbinary.business.context.configuration.ContextConfigurationDomDocumentMapping import ContextConfigurationDomDocumentMapping
# from org.allbinary.business.context.configuration.ContextConfigurationInterface import ContextConfigurationInterface
# from org.allbinary.business.context.configuration.ContextConfigurationInterfaceFactory import ContextConfigurationInterfaceFactory
# from org.allbinary.business.context.configuration.ContextConfigurationPathUtil import ContextConfigurationPathUtil
# from org.allbinary.logic.communication.http.request.RequestParams import RequestParams
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.crypt.file.CryptFileWriter import CryptFileWriter
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.SynchObject import SynchObject


