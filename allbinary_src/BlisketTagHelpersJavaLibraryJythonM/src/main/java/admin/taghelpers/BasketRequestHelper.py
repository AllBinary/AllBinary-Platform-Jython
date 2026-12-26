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
class BasketRequestHelper(TagHelper):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("basicItemData", None)
        vars(self).setdefault("weblisketSession", None)
        vars(self).setdefault("storeFrontInterface", None)
        vars(self).setdefault("propertiesHashMap", None)
        vars(self).setdefault("pageContext", None)
        vars(self).setdefault("request", None)
        vars(self).setdefault("id", None)
        vars(self).setdefault("num", None)
        vars(self).setdefault("MAX", 0)

    def _init_fields(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.basicItemData = BasicItemData.getInstance()
        if "weblisketSession" not in vars(self): self.weblisketSession = None
        if "storeFrontInterface" not in vars(self): self.storeFrontInterface = None
        if "propertiesHashMap" not in vars(self): self.propertiesHashMap = None
        if "pageContext" not in vars(self): self.pageContext = None
        if "request" not in vars(self): self.request = None
        if "id" not in vars(self): self.id = None
        if "num" not in vars(self): self.num = None
        self.MAX = 200
    

    @java_hints(propertiesHashMap="HashMap", pageContext="PageContext")
    def __init__(self, propertiesHashMap, pageContext):
        BasketRequestHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFront import StoreFront
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
        super(BasketRequestHelper, self).__init__()
        BasketRequestHelper._init_fields(self)
        self.propertiesHashMap = propertiesHashMap
        self.pageContext = pageContext
        self.request = pageContext.getRequest()
        storeName = propertiesHashMap.get(StoreFrontData.getInstance().NAME)
        if storeName is not None:
            self.storeFrontInterface = StoreFrontFactory.getInstance(storeName)
        else:
            self.storeFrontInterface = StoreFront()
        self.weblisketSession = WeblisketSession(propertiesHashMap, pageContext)
        self.getFormData()
    

    def getFormData(self):
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketData import BasketData
        self.id = self.request.getParameter(self.basicItemData.ID)
        self.num = self.request.getParameter(BasketData.ITEMTOTALINBASKET)
    

    def addItemToBasket(self):
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if self.id is not None and self.num is not None:
                basket = self.weblisketSession.getOrder().getBasket()
                if InventoryEntityFactory.getInstance().getInventoryEntityInstance().getItem(self.id) is None:
                    return False
                basket.addItem(self.id, self.num)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF("Successfully added item to Basket", self, "addItemToBasket()")
            return True
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "addItemToBasket()", e)
            return False
    

    def removeItemFromBasket(self):
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if self.id is not None:
                basket = self.weblisketSession.getOrder().getBasket()
                basket.removeItem(self.id)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF("Successfully removed item from Basket", self, "removeItemFromBasket()")
            return True
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "removeItemFromBasket()", e)
            return False
    

    def adjustBasket(self):
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            basket = self.weblisketSession.getOrder().getBasket()
            if self.id is not None and self.num is not None:
                basket.adjustItem(self.id, self.num)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF("Successfull Adjusted Basket", self, "adjustBasket()")
            return True
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "adjustBasket()", e)
            return False
# from java.util.HashMap import HashMap
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.context.modules.storefront.StoreFront import StoreFront
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.commerce.inventory.basket.BasketData import BasketData
# from org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
# from org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
# from org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


