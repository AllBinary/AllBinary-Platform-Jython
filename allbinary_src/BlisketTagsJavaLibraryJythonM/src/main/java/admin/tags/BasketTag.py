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
# package admin.tags

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.tags.CustomTagSupport import CustomTagSupport


@java_inherited_overloads
class BasketTag(CustomTagSupport):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("command", None)
        vars(self).setdefault("storeName", None)
        vars(self).setdefault("propertiesHashMap", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "command" not in vars(self): self.command = None
        if "storeName" not in vars(self): self.storeName = None
        if "propertiesHashMap" not in vars(self): self.propertiesHashMap = None
    

    def __init__(self):
        BasketTag._java_defaults(self)
        super(BasketTag, self).__init__()
        BasketTag._init_fields(self)
    

    @java_hints(command="str")
    def setCommand(self, command):
        self.command = command
    

    @java_hints(value="str")
    def setStoreName(self, value):
        self.storeName = value
    

    # throws LicensingException
    def isBasketEmpty(self):
        from ab.admin.taghelpers.BasketHelperFactory import BasketHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = BasketHelperFactory().getInstance(self.propertiesHashMap, self.pageContext)
            method = type(anyType).getMethod("isBasketEmpty", None)
            emptyBoolean = method.invoke(anyType, None)
            return emptyBoolean
        except LicensingException as e:
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "isBasketEmpty()", e)
            return True
    

    # throws LicensingException
    def addItemToBasket(self):
        from ab.admin.taghelpers.BasketRequestHelperFactory import BasketRequestHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = BasketRequestHelperFactory().getInstance(self.propertiesHashMap, self.pageContext)
            method = type(anyType).getMethod("addItemToBasket", None)
            emptyBoolean = method.invoke(anyType, None)
            return emptyBoolean
        except LicensingException as e:
            raise e
        except Exception as e:
            error = "Failed to add item from Basket"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "addItemToBasket()", e)
            return False
    

    # throws LicensingException
    def removeItemFromBasket(self):
        from ab.admin.taghelpers.BasketRequestHelperFactory import BasketRequestHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = BasketRequestHelperFactory().getInstance(self.propertiesHashMap, self.pageContext)
            method = type(anyType).getMethod("removeItemFromBasket", None)
            emptyBoolean = method.invoke(anyType, None)
            return emptyBoolean
        except LicensingException as e:
            raise e
        except Exception as e:
            error = "Failed to remove item from Basket"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "removeItemFromBasket()", e)
            return False
    

    # throws LicensingException
    def adjustBasket(self):
        from ab.admin.taghelpers.BasketRequestHelperFactory import BasketRequestHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = BasketRequestHelperFactory().getInstance(self.propertiesHashMap, self.pageContext)
            method = type(anyType).getMethod("adjustBasket", None)
            emptyBoolean = method.invoke(anyType, None)
            return emptyBoolean
        except LicensingException as e:
            raise e
        except Exception as e:
            error = "Failed to Adjust Basket"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "adjustBasket()", e)
            return False
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketData import BasketData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        try:
            if self.command is not None:
                self.propertiesHashMap = StdUtil.getInstance().createHashMap()
                self.propertiesHashMap.put(StoreFrontData.getInstance().NAME, self.storeName)
                if java_compare_to(self.command, BasketData.INSERT) == 0:
                    if not (self.addItemToBasket()):
                        self.pageContext.getOut().println("Item is not currently being sold.<p/>")
                elif java_compare_to(self.command, BasketData.DELETE) == 0:
                    self.removeItemFromBasket()
                elif java_compare_to(self.command, BasketData.ADJUST) == 0:
                    self.adjustBasket()
                elif java_compare_to(self.command, BasketData.ISEMPTY) == 0:
                    if java_predicate(self, "isBasketEmpty"):
                        return self.EVAL_BODY_INCLUDE
                    else:
                        return self.SKIP_BODY
            return self.SKIP_BODY
        except LicensingException as e:
            AbResponseHandler.sendJspTagLicensingRedirect(self.pageContext, e)
            return self.SKIP_BODY
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
# from java.lang.reflect.Method import Method
# from java.util.HashMap import HashMap
# from javax.servlet.jsp.JspTagException import JspTagException
# from admin.taghelpers.BasketHelperFactory import BasketHelperFactory
# from admin.taghelpers.BasketRequestHelperFactory import BasketRequestHelperFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.user.commerce.inventory.basket.BasketData import BasketData
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


