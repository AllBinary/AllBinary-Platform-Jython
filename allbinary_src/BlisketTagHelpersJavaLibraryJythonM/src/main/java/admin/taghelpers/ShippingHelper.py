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
from ab.admin.taghelpers.TagHelper import TagHelper


@java_inherited_overloads
class ShippingHelper(TagHelper):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("weblisketSession", None)
        vars(self).setdefault("storeFrontInterface", None)
        vars(self).setdefault("propertiesHashMap", None)
        vars(self).setdefault("pageContext", None)
        vars(self).setdefault("request", None)
        vars(self).setdefault("shippingType", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "weblisketSession" not in vars(self): self.weblisketSession = None
        if "storeFrontInterface" not in vars(self): self.storeFrontInterface = None
        if "propertiesHashMap" not in vars(self): self.propertiesHashMap = None
        if "pageContext" not in vars(self): self.pageContext = None
        if "request" not in vars(self): self.request = None
        if "shippingType" not in vars(self): self.shippingType = None
    

    @java_hints(hashMap="HashMap", pageContext="PageContext")
    def __init__(self, hashMap, pageContext):
        ShippingHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
        super(ShippingHelper, self).__init__()
        ShippingHelper._init_fields(self)
        self.pageContext = pageContext
        self.request = pageContext.getRequest()
        storeName = hashMap.get(StoreFrontData.getInstance().NAME)
        if storeName is not None:
            self.storeFrontInterface = StoreFrontFactory.getInstance(storeName)
        self.weblisketSession = WeblisketSession(hashMap, pageContext)
        self.getFormData()
    

    def getFormData(self):
        from ab.org.allbinary.business.user.commerce.shipping.ShippingMethodData import ShippingMethodData
        self.shippingType = self.request.getParameter(ShippingMethodData.NAME)
    

    def setShippingType(self):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = "Successfully Set Shipping Type"
            order = self.weblisketSession.getOrder()
            order.setShippingMethod(self.shippingType)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, "setShippingType()")
            return success
        except Exception as e:
            error = "Failed to view Shipping Type"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "setShippingType()", e)
            return error
# from java.util.HashMap import HashMap
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
# from org.allbinary.business.user.commerce.shipping.ShippingMethodData import ShippingMethodData
# from org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


