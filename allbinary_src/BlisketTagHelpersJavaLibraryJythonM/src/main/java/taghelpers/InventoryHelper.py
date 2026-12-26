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
# package taghelpers

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.admin.taghelpers.TagHelper import TagHelper


@java_inherited_overloads
class InventoryHelper(TagHelper):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("basicItemData", None)
        vars(self).setdefault("weblisketSession", None)
        vars(self).setdefault("response", None)
        vars(self).setdefault("request", None)
        vars(self).setdefault("streetAddress", None)
        vars(self).setdefault("id", None)
        vars(self).setdefault("searchRequest", None)

    def _init_fields(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.basicItemData = BasicItemData.getInstance()
        if "weblisketSession" not in vars(self): self.weblisketSession = None
        if "response" not in vars(self): self.response = None
        if "request" not in vars(self): self.request = None
        if "streetAddress" not in vars(self): self.streetAddress = None
        if "id" not in vars(self): self.id = None
        if "searchRequest" not in vars(self): self.searchRequest = None
    

    @java_hints(propertiesHashMap="HashMap", pageContext="PageContext")
    def __init__(self, propertiesHashMap, pageContext):
        InventoryHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.logic.communication.http.AcceptableResponseGenerator import AcceptableResponseGenerator
        from ab.org.allbinary.logic.control.search.SearchParams import SearchParams
        from ab.org.allbinary.logic.control.search.SearchRequest import SearchRequest
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        super(InventoryHelper, self).__init__()
        InventoryHelper._init_fields(self)
        self.response = pageContext.getResponse()
        self.request = pageContext.getRequest()
        storeName = propertiesHashMap.get(StoreFrontData.getInstance().NAME)
        xslFile = propertiesHashMap.get(TransformInfoData.getInstance().TEMPLATEFILENAME)
        if storeName is not None:
            storeFrontInterface = StoreFrontFactory.getInstance(storeName)
            contentType = AcceptableResponseGenerator.getInstance().get(self.request)
            searchParams = SearchParams(self.request)
            self.searchRequest = SearchRequest(storeFrontInterface, searchParams, xslFile, contentType, propertiesHashMap, pageContext)
        self.getFormData()
    

    def getFormData(self):
        self.id = self.request.getParameter(self.basicItemData.ID)
    

    def viewSummary(self):
        from ab.views.admin.inventory.listings.InventoryViewFactory import InventoryViewFactory
        from ab.views.admin.inventory.listings.InventoryViewSearchInterface import InventoryViewSearchInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            inventoryViewSearchInterface = InventoryViewFactory.getInstance(self.searchRequest)
            result = inventoryViewSearchInterface.getProduct(self.id)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF("Successfull Inventory View Summary", self, "viewSummary()")
            return result
        except Exception as e:
            error = "Failed to View Summary"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "viewSummary()", e)
            return (error if error is not None else "null") + "<br>" + "Exception: " + java_str(e) + "<br>"
    

    def search(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.views.admin.inventory.listings.InventoryViewFactory import InventoryViewFactory
        from ab.views.admin.inventory.listings.InventoryViewSearchInterface import InventoryViewSearchInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringUtil = StringUtil.getInstance()
            keywords = self.searchRequest.getParams().get().get(self.basicItemData.KEYWORDS)
            if keywords is None or java_compare_to(keywords, stringUtil.EMPTY_STRING) == 0:
                return "Please enter a keyword in the search field above the Search button."
            inventoryViewSearchInterface = InventoryViewFactory.getInstance(self.searchRequest)
            result = inventoryViewSearchInterface.searchSingleDynamicPage()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF("Successful Inventory Dynamic Search", self, "searchSingleDynamicPage()")
            return result
        except Exception as e:
            error = "Failed to search Inventory by keyword"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "searchSingleDynamicPage()", e)
            return (error if error is not None else "null") + "<br>" + "Exception: " + java_str(e) + "<br>"
# from java.util.HashMap import HashMap
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.http.HttpServletResponse import HttpServletResponse
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.address.StreetAddress import StreetAddress
# from org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
# from org.allbinary.logic.communication.http.AcceptableResponseGenerator import AcceptableResponseGenerator
# from org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.search.SearchParams import SearchParams
# from org.allbinary.logic.control.search.SearchRequest import SearchRequest
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
# from views.admin.inventory.listings.InventoryViewFactory import InventoryViewFactory
# from views.admin.inventory.listings.InventoryViewSearchInterface import InventoryViewSearchInterface
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


