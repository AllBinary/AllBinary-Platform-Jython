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
class OrderHistoryHelper(TagHelper):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("weblisketSession", None)
        vars(self).setdefault("storeFrontInterface", None)
        vars(self).setdefault("propertiesHashMap", None)
        vars(self).setdefault("pageContext", None)
        vars(self).setdefault("request", None)
        vars(self).setdefault("streetAddress", None)
        vars(self).setdefault("id", None)
        vars(self).setdefault("groupId", None)
        vars(self).setdefault("status", None)
        vars(self).setdefault("newStatus", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "weblisketSession" not in vars(self): self.weblisketSession = None
        if "storeFrontInterface" not in vars(self): self.storeFrontInterface = None
        if "propertiesHashMap" not in vars(self): self.propertiesHashMap = None
        if "pageContext" not in vars(self): self.pageContext = None
        if "request" not in vars(self): self.request = None
        if "streetAddress" not in vars(self): self.streetAddress = None
        if "id" not in vars(self): self.id = None
        if "groupId" not in vars(self): self.groupId = None
        if "status" not in vars(self): self.status = None
        if "newStatus" not in vars(self): self.newStatus = None
    

    @java_hints(propertiesHashMap="HashMap", pageContext="PageContext")
    def __init__(self, propertiesHashMap, pageContext):
        OrderHistoryHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        super(OrderHistoryHelper, self).__init__()
        OrderHistoryHelper._init_fields(self)
        self.propertiesHashMap = propertiesHashMap
        self.pageContext = pageContext
        self.request = pageContext.getRequest()
        storeName = propertiesHashMap.get(StoreFrontData.getInstance().NAME)
        self.newStatus = propertiesHashMap.get(OrderHistoryData.STATUS)
        if storeName is not None:
            self.storeFrontInterface = StoreFrontFactory.getInstance(storeName)
        self.getFormData()
    

    def getFormData(self):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.shipping.ShippingMethodData import ShippingMethodData
        self.id = self.request.getParameter(OrderData.ID)
        self.groupId = self.request.getParameter(ShippingMethodData.GROUP)
        if self.newStatus is None:
            self.newStatus = self.request.getParameter(OrderHistoryData.STATUS)
    

    def setOrderStatus(self):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryFactory import OrderHistoryFactory
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryInterface import OrderHistoryInterface
        from ab.org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntityFactory import OrderHistoryEntityFactory
        from ab.org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntityInterface import OrderHistoryEntityInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = "Status successfully set to: " + (self.status if self.status is not None else "null")
            orderReviewInterface = OrderHistoryFactory.getInstance(self.id)
            status = orderReviewInterface.getStatus()
            if java_compare_to(status, OrderHistoryData.CANCELLED) == 0:
                return "Order " + (self.id if self.id is not None else "null") + " Already Cancelled<br/>"
            elif java_compare_to(status, OrderHistoryData.SHIPPED) == 0:
                return "Order " + (self.id if self.id is not None else "null") + " Already Shipped. You can't cancel a shipped order.<br/>"
            elif java_compare_to(status, OrderHistoryData.PREPROCESSING) == 0:
                return "Order " + (self.id if self.id is not None else "null") + " has been cancelled.<br/>"
            elif java_compare_to(status, OrderHistoryData.PARTIALLYSHIPPED) == 0:
                return "Order " + (self.id if self.id is not None else "null") + " Partially Shipped. You can cancel unshipped items, but not the whole order.<br/>"
            elif java_compare_to(status, OrderHistoryData.PROCESSING) == 0:
                orderHistoryEntityInterface = OrderHistoryEntityFactory.getInstance()
                orderHistoryEntityInterface.setStatus(self.id, self.newStatus)
                return "Order " + (self.id if self.id is not None else "null") + " has been cancelled.<br/>"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, "setOrderStatus()")
            return "Error Setting Order Status"
        except Exception as e:
            error = "Failed to set order status"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "setOrderStatus()", e)
            return (error if error is not None else "null") + "<br/>" + "Exception: " + java_str(e) + "<br/>"
# from java.util.HashMap import HashMap
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.address.StreetAddress import StreetAddress
# from org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
# from org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
# from org.allbinary.business.user.commerce.inventory.order.OrderHistoryFactory import OrderHistoryFactory
# from org.allbinary.business.user.commerce.inventory.order.OrderHistoryInterface import OrderHistoryInterface
# from org.allbinary.business.user.commerce.shipping.ShippingMethodData import ShippingMethodData
# from org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntityFactory import OrderHistoryEntityFactory
# from org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntityInterface import OrderHistoryEntityInterface
# from org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


