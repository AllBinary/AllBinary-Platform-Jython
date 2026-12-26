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
class BillingAddressTag(TableTag):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("value", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "value" not in vars(self): self.value = None
    

    def __init__(self):
        BillingAddressTag._java_defaults(self)
        from ab.admin.taghelpers.BillingAddressHelperFactory import BillingAddressHelperFactory
        super(BillingAddressTag, self).__init__()
        BillingAddressTag._init_fields(self)
        self.setTagHelperFactory(BillingAddressHelperFactory())
        self.setTagRequestHelperFactory(BillingAddressHelperFactory())
    

    @java_hints(value="str")
    def setValue(self, value):
        self.value = value
    

    # throws LicensingException
    def set(self):
        from ab.admin.taghelpers.BillingAddressHelperFactory import BillingAddressHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = BillingAddressHelperFactory().getInstance(self.getPropertiesHashMap(), self.pageContext)
            addressHelperClass = type(anyType)
            method = addressHelperClass.getMethod("set", None)
            result = method.invoke(anyType, None)
            return result
        except LicensingException as e:
            raise e
        except Exception as e:
            error = "Failed to set billing Address"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "set()", e)
            return error
    

    # throws LicensingException
    def setToShippingAddress(self):
        from ab.admin.taghelpers.BillingAddressHelperFactory import BillingAddressHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = BillingAddressHelperFactory().getInstance(self.getPropertiesHashMap(), self.pageContext)
            addressHelperClass = type(anyType)
            method = addressHelperClass.getMethod("setToShippingAddress", None)
            result = method.invoke(anyType, None)
            return result
        except LicensingException as e:
            raise e
        except Exception as e:
            error = "Failed to Set Billing address to Shipping Address"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "setToShippingAddress()", e)
            return error
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.business.user.address.BillingAddressData import BillingAddressData
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        try:
            if java_predicate(self, "isEnabled"):
                if self.getCommand() is not None:
                    if java_compare_to(self.getCommand(), BillingAddressData.SELECT) == 0:
                        self.set()
                        return self.EVAL_BODY_INCLUDE
                    elif java_compare_to(self.getCommand(), BillingAddressData.SETTOSHIPPINGADDRESS) == 0:
                        self.setToShippingAddress()
                    else:
                        return java_super_call(super(BillingAddressTag, self), "doStartTag")
            return self.SKIP_BODY
        except LicensingException as e:
            AbResponseHandler.sendJspTagLicensingRedirect(self.pageContext, e)
            return self.SKIP_BODY
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
# from java.lang.reflect.Method import Method
# from javax.servlet.jsp.JspTagException import JspTagException
# from admin.taghelpers.BillingAddressHelperFactory import BillingAddressHelperFactory
# from org.allbinary.business.user.address.BillingAddressData import BillingAddressData
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


