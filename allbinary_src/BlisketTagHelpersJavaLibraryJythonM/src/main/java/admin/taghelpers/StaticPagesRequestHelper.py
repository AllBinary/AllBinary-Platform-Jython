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
# package admin.taghelpers

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.business.context.AbContext import AbContext
from ab.admin.taghelpers.TagHelperInterface import TagHelperInterface


@java_inherited_overloads
class StaticPagesRequestHelper(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbContext, TagHelperInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("abeClientInformation", None)
        vars(self).setdefault("request", None)
        vars(self).setdefault("storeName", None)
        vars(self).setdefault("searchParams", None)
        vars(self).setdefault("xslFile", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
        self.logUtil = LogUtil.getInstance()
        self.abeClientInformation = ServiceClientInformationInterfaceFactory.getInstance()
        if "request" not in vars(self): self.request = None
        if "storeName" not in vars(self): self.storeName = None
        if "searchParams" not in vars(self): self.searchParams = None
        if "xslFile" not in vars(self): self.xslFile = None
    

    @java_hints(propertiesHashMap="HashMap", pageContext="PageContext")
    def __init__(self, propertiesHashMap, pageContext):
        StaticPagesRequestHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        super(StaticPagesRequestHelper, self).__init__(propertiesHashMap, pageContext)
        StaticPagesRequestHelper._init_fields(self)
        self.request = pageContext.getRequest()
        self.xslFile = propertiesHashMap.get(TransformInfoData.getInstance().TEMPLATEFILENAME)
        self.getFormData()
    

    def getFormData(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.logic.control.search.SearchParams import SearchParams
        self.storeName = self.request.getParameter(StoreFrontData.getInstance().NAME)
        self.searchParams = SearchParams(self.request)
    

    # throws Exception
    def email(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventNameData import UserEmailEventNameData
        from ab.org.allbinary.logic.communication.smtp.event.handler.UserEmailEventHandler import UserEmailEventHandler
        from ab.org.allbinary.logic.communication.smtp.event.handler.factory.AdminUserEmailEventHandlerSingletons import AdminUserEmailEventHandlerSingletons
        from ab.org.allbinary.logic.communication.smtp.event.handler.factory.StoreAdminUserEmailEventHandlerSingletons import StoreAdminUserEmailEventHandlerSingletons
        from ab.org.allbinary.logic.communication.smtp.info.AdminEmailInfo import AdminEmailInfo
        from ab.org.allbinary.logic.communication.smtp.info.BasicEmailInfo import BasicEmailInfo
        from ab.org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo
        from ab.org.allbinary.logic.communication.smtp.info.StoreEmailInfo import StoreEmailInfo
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
                self.logUtil.putF("Generated Static Pages Notification Email", self, "email")
            storeFrontInterface = StoreFrontFactory.getInstance(self.storeName)
            adminEmailSubject = "Generated Static Pages Email Notification"
            adminEmailTextBody = "Generated static pages for store: " + (self.storeName if self.storeName is not None else "null")
            adminBasicEmailInfo = AdminEmailInfo(adminEmailSubject, adminEmailTextBody)
            storeAdminBasicEmailInfo = StoreEmailInfo(storeFrontInterface, adminEmailSubject, adminEmailTextBody)
            storeAdminEmailInfo = EmailInfo(storeAdminBasicEmailInfo)
            adminEmailInfo = EmailInfo(adminBasicEmailInfo)
            adminUserEmailEventHandler = AdminUserEmailEventHandlerSingletons.getInstance().getInstance(self.abeClientInformation, UserEmailEventNameData.STOREGENERATINGSTATICPAGES)
            storeAdminUserEmailEventHandler = StoreAdminUserEmailEventHandlerSingletons.getInstance().getInstance(UserEmailEventNameData.STOREGENERATINGSTATICPAGES, self.abeClientInformation, storeFrontInterface)
            storeAdminUserEmailEventHandler.receiveEmailInfo(UserEmailEventNameData.STOREGENERATINGSTATICPAGES, storeAdminEmailInfo)
            adminUserEmailEventHandler.receiveEmailInfo(UserEmailEventNameData.STOREGENERATINGSTATICPAGES, adminEmailInfo)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGINGERROR):
                self.logUtil.put(self.commonStrings.FAILURE, self, "email", e)
    

    def generateStaticPages(self):
        from ab.org.allbinary.logic.communication.http.AcceptableResponseGenerator import AcceptableResponseGenerator
        from ab.org.allbinary.logic.control.search.SearchRequest import SearchRequest
        from ab.views.admin.inventory.listings.ProductListingFactory import ProductListingFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            contentType = AcceptableResponseGenerator.getInstance().get(self.request)
            searchRequest = SearchRequest(None, self.searchParams, self.xslFile, contentType, self.getPropertiesHashMap(), self.getPageContext())
            success = ProductListingFactory.getInstance(searchRequest).generateAll(self.storeName)
            self.email()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, "generateStaticPages()")
            return success
        except Exception as e:
            error = "Failed to generate staticpages table"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "generateStaticPages()", e)
            return error
    

    def makePublic(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.file.FileUtil import FileUtil
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            storeFrontInterface = StoreFrontFactory.getInstance(self.storeName)
            fromAbPath = AbPath((_js if [_js for _js in (storeFrontInterface.getTestHtmlPath(),)][0] is not None else "null") + (_js if [_js for _js in (storeFrontInterface.getStaticPath(),)][0] is not None else "null"), StringUtil.getInstance().EMPTY_STRING)
            toAbPath = AbPath((_js if [_js for _js in (URLGLOBALS.getWebappPath(),)][0] is not None else "null") + (_js if [_js for _js in (storeFrontInterface.getName(),)][0] is not None else "null") + (_js if [_js for _js in (AbPathData.getInstance().SEPARATOR,)][0] is not None else "null") + (_js if [_js for _js in (storeFrontInterface.getStaticPath(),)][0] is not None else "null"), StringUtil.getInstance().EMPTY_STRING)
            FileUtil.getInstance().copy(fromAbPath, toAbPath)
            success = "Made Public"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, "makePublic()")
            return success
        except Exception as e:
            error = "Failed to makePublic"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "makePublic()", e)
            return error
# from java.util.HashMap import HashMap
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.http.AcceptableResponseGenerator import AcceptableResponseGenerator
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.smtp.event.UserEmailEventNameData import UserEmailEventNameData
# from org.allbinary.logic.communication.smtp.event.handler.UserEmailEventHandler import UserEmailEventHandler
# from org.allbinary.logic.communication.smtp.event.handler.factory.AdminUserEmailEventHandlerSingletons import AdminUserEmailEventHandlerSingletons
# from org.allbinary.logic.communication.smtp.event.handler.factory.StoreAdminUserEmailEventHandlerSingletons import StoreAdminUserEmailEventHandlerSingletons
# from org.allbinary.logic.communication.smtp.info.AdminEmailInfo import AdminEmailInfo
# from org.allbinary.logic.communication.smtp.info.BasicEmailInfo import BasicEmailInfo
# from org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo
# from org.allbinary.logic.communication.smtp.info.StoreEmailInfo import StoreEmailInfo
# from org.allbinary.logic.control.search.SearchParams import SearchParams
# from org.allbinary.logic.control.search.SearchRequest import SearchRequest
# from org.allbinary.logic.io.file.FileUtil import FileUtil
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
# from org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
# from views.admin.inventory.listings.ProductListingFactory import ProductListingFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


