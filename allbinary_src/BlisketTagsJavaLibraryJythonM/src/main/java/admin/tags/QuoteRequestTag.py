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
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.admin.tags.TableTag import TableTag


@java_inherited_overloads
class QuoteRequestTag(TableTag):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("storeName", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "storeName" not in vars(self): self.storeName = None
    

    def __init__(self):
        QuoteRequestTag._java_defaults(self)
        from ab.admin.taghelpers.QuoteHelperFactory import QuoteHelperFactory
        from ab.admin.taghelpers.QuoteRequestHelperFactory import QuoteRequestHelperFactory
        super(QuoteRequestTag, self).__init__()
        QuoteRequestTag._init_fields(self)
        self.setTagHelperFactory(QuoteHelperFactory())
        self.setTagRequestHelperFactory(QuoteRequestHelperFactory())
    

    @java_hints(storeName="str")
    def setStoreName(self, storeName):
        self.storeName = storeName
    

    # throws LicensingException
    def email(self):
        from ab.admin.taghelpers.QuoteHelperFactory import QuoteHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = QuoteHelperFactory().getInstance(self.getPropertiesHashMap(), self.pageContext)
            helperClass = type(anyType)
            method = helperClass.getMethod("email", None)
            result = method.invoke(anyType, None)
            return result
        except LicensingException as e:
            raise e
        except Exception as e:
            error = "Failed to send QuoteRequest emails"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "sendEmail()", e)
            return error
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        try:
            if self.getCommand() is not None:
                self.getPropertiesHashMap().put(StoreFrontData.getInstance().NAME, self.storeName)
                if java_compare_to(self.getCommand(), "EMAIL") == 0:
                    self.email()
                    return self.EVAL_BODY_INCLUDE
                else:
                    return java_super_call(super(QuoteRequestTag, self), "doStartTag")
            return self.SKIP_BODY
        except LicensingException as e:
            AbResponseHandler.sendJspTagLicensingRedirect(self.pageContext, e)
            return self.SKIP_BODY
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
# from java.lang.reflect.Method import Method
# from javax.servlet.jsp.JspTagException import JspTagException
# from admin.taghelpers.QuoteHelperFactory import QuoteHelperFactory
# from admin.taghelpers.QuoteRequestHelperFactory import QuoteRequestHelperFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


