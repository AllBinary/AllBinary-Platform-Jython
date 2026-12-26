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
class ShippingAddressTag(TableTag):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("value", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "value" not in vars(self): self.value = None
    

    def __init__(self):
        ShippingAddressTag._java_defaults(self)
        from ab.admin.taghelpers.ShippingAddressHelperFactory import ShippingAddressHelperFactory
        super(ShippingAddressTag, self).__init__()
        ShippingAddressTag._init_fields(self)
        self.setTagHelperFactory(ShippingAddressHelperFactory())
        self.setTagRequestHelperFactory(ShippingAddressHelperFactory())
    

    @java_hints(value="str")
    def setValue(self, value):
        self.value = value
    

    # throws LicensingException
    def set(self):
        from ab.admin.taghelpers.ShippingAddressHelperFactory import ShippingAddressHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = ShippingAddressHelperFactory().getInstance(self.getPropertiesHashMap(), self.pageContext)
            addressHelperClass = type(anyType)
            method = addressHelperClass.getMethod("set", None)
            result = method.invoke(anyType, None)
            return result
        except LicensingException as e:
            raise e
        except Exception as e:
            error = "Failed to set Shipping Address"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "set()", e)
            return error
    

    # throws LicensingException
    def setToBillingAddress(self):
        from ab.admin.taghelpers.ShippingAddressHelperFactory import ShippingAddressHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = ShippingAddressHelperFactory().getInstance(self.getPropertiesHashMap(), self.pageContext)
            addressHelperClass = type(anyType)
            method = addressHelperClass.getMethod("setToBillingAddress", None)
            result = method.invoke(anyType, None)
            return result
        except LicensingException as e:
            raise e
        except Exception as e:
            error = "Failed Setting Shipping address to Billing Address"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "setShippingAddressToBillingAddress()", e)
            return error
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.business.user.address.ShippingAddressData import ShippingAddressData
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        try:
            if java_predicate(self, "isEnabled"):
                if self.getCommand() is not None:
                    if java_compare_to(self.getCommand(), ShippingAddressData.SELECT) == 0:
                        self.set()
                        return self.EVAL_BODY_INCLUDE
                    elif java_compare_to(self.getCommand(), ShippingAddressData.SETTOBILLINGADDRESS) == 0:
                        self.setToBillingAddress()
                    else:
                        return java_super_call(super(ShippingAddressTag, self), "doStartTag")
            return self.SKIP_BODY
        except LicensingException as e:
            AbResponseHandler.sendJspTagLicensingRedirect(self.pageContext, e)
            return self.SKIP_BODY
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
# from java.lang.reflect.Method import Method
# from javax.servlet.jsp.JspTagException import JspTagException
# from admin.taghelpers.ShippingAddressHelperFactory import ShippingAddressHelperFactory
# from org.allbinary.business.user.address.ShippingAddressData import ShippingAddressData
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


