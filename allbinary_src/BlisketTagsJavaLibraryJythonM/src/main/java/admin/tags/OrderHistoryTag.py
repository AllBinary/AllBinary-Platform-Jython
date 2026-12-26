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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.admin.tags.TableTag import TableTag


@java_inherited_overloads
class OrderHistoryTag(TableTag):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("status", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "status" not in vars(self): self.status = None
    

    def __init__(self):
        OrderHistoryTag._java_defaults(self)
        from ab.admin.taghelpers.OrderHistoryHelperFactory import OrderHistoryHelperFactory
        from ab.admin.taghelpers.OrderHistoryRequestHelperFactory import OrderHistoryRequestHelperFactory
        super(OrderHistoryTag, self).__init__()
        OrderHistoryTag._init_fields(self)
        self.setTagHelperFactory(OrderHistoryHelperFactory())
        self.setTagRequestHelperFactory(OrderHistoryRequestHelperFactory())
    

    @java_hints(value="str")
    def setStatus(self, value):
        self.status = value
    

    # throws LicensingException
    def setOrderStatus(self):
        from ab.admin.taghelpers.OrderHistoryRequestHelperFactory import OrderHistoryRequestHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            request = self.pageContext.getRequest()
            anyType = OrderHistoryRequestHelperFactory().getInstance(self.getPropertiesHashMap(), self.pageContext)
            if self.status is None:
                helperClass = type(anyType)
                method = helperClass.getMethod("setOrderStatus", None)
                result = method.invoke(anyType, None)
                return result
            else:
                helperClass = type(anyType)
                methodParams = [type(self.status)]
                method = helperClass.getMethod("setOrderStatus", methodParams)
                methodArgs = [self.status]
                result = method.invoke(anyType, methodArgs)
                return result
        except LicensingException as e:
            raise e
        except Exception as e:
            error = "Failed to set Order Status"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "setOrderStatus()", e)
            return error
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        try:
            if java_predicate(self, "isEnabled"):
                if self.getCommand() is not None:
                    self.getPropertiesHashMap().put(OrderHistoryData.STATUS, self.status)
                    if java_compare_to(self.getCommand(), OrderHistoryData.SETSTATUS) == 0:
                        self.setOrderStatus()
                    else:
                        return java_super_call(super(OrderHistoryTag, self), "doStartTag")
            return self.SKIP_BODY
        except LicensingException as e:
            AbResponseHandler.sendJspTagLicensingRedirect(self.pageContext, e)
            return self.SKIP_BODY
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
# from java.lang.reflect.Method import Method
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.JspTagException import JspTagException
# from admin.taghelpers.OrderHistoryHelperFactory import OrderHistoryHelperFactory
# from admin.taghelpers.OrderHistoryRequestHelperFactory import OrderHistoryRequestHelperFactory
# from org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


