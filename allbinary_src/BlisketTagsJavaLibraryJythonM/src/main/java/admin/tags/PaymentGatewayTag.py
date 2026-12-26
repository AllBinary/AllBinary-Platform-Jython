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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.admin.tags.TableTag import TableTag


@java_inherited_overloads
class PaymentGatewayTag(TableTag):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self):
        PaymentGatewayTag._java_defaults(self)
        from ab.admin.taghelpers.PaymentGatewayHelperFactory import PaymentGatewayHelperFactory
        super(PaymentGatewayTag, self).__init__()
        PaymentGatewayTag._init_fields(self)
        self.setTagHelperFactory(PaymentGatewayHelperFactory())
        self.setTagRequestHelperFactory(PaymentGatewayHelperFactory())
    

    # throws LicensingException, Exception
    def process(self):
        from ab.admin.taghelpers.PaymentGatewayHelperFactory import PaymentGatewayHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = PaymentGatewayHelperFactory().getInstance(self.getPropertiesHashMap(), self.pageContext)
            helperClass = type(anyType)
            method = helperClass.getMethod(self.commonStrings.PROCESS, None)
            result = method.invoke(anyType, None)
            return result
        except LicensingException as e:
            self.logUtil.put("LicensingException", self, self.commonStrings.PROCESS, e)
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.PROCESS, e)
            raise e
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        try:
            if java_predicate(self, "isEnabled"):
                if java_compare_to(self.getCommand(), GLOBALS2.AUTHORIZEORDEREVALBODYONERROR) == 0 or java_compare_to(self.getCommand(), GLOBALS2.AUTHORIZEORDERANDEVALBODY) == 0 or java_compare_to(self.getCommand(), GLOBALS2.AUTHORIZEFORMEVALBODYONERROR) == 0:
                    output = self.process()
                    if True:
                        self.pageContext.getOut().print_((output if output is not None else "null") + "<br />")
                    if java_compare_to(self.getCommand(), GLOBALS2.AUTHORIZEORDEREVALBODYONERROR) == 0:
                        return self.SKIP_BODY
                    else:
                        return self.EVAL_BODY_INCLUDE
                else:
                    return java_super_call(super(PaymentGatewayTag, self), "doStartTag")
            return self.SKIP_BODY
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
# from java.lang.reflect.Method import Method
# from javax.servlet.jsp.JspTagException import JspTagException
# from admin.taghelpers.PaymentGatewayHelperFactory import PaymentGatewayHelperFactory
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from org.allbinary.globals.GLOBALS2 import GLOBALS2
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


