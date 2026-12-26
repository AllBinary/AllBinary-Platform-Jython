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
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.tags.CustomTagSupport import CustomTagSupport


@java_inherited_overloads
class BasicTextEmailTag(CustomTagSupport):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("subject", None)
        vars(self).setdefault("body", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "subject" not in vars(self): self.subject = None
        if "body" not in vars(self): self.body = None
    

    def __init__(self):
        BasicTextEmailTag._java_defaults(self)
        super(BasicTextEmailTag, self).__init__()
        BasicTextEmailTag._init_fields(self)
    

    @java_hints(value="str")
    def setSubject(self, value):
        self.subject = value
    

    @java_hints(value="str")
    def setBody(self, value):
        self.body = value
    

    def send(self):
        from ab.java.util.HashMap import HashMap
        from ab.admin.taghelpers.BasicTextEmailHelperFactory import BasicTextEmailHelperFactory
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            propertiesHashMap = StdUtil.getInstance().createHashMap()
            propertiesHashMap.put("Subject", self.subject)
            propertiesHashMap.put("Body", self.body)
            anyType = BasicTextEmailHelperFactory().getInstance(propertiesHashMap, self.pageContext)
            method = type(anyType).getMethod("send", None)
            method.invoke(anyType, None)
            return "Email Sent"
        except Exception as e:
            error = "Failed to Send Email."
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "send()", e)
            return error
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        try:
            self.pageContext.getOut().print_(self.send())
            return self.SKIP_BODY
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
# from java.lang.reflect.Method import Method
# from java.util.HashMap import HashMap
# from javax.servlet.jsp.JspTagException import JspTagException
# from admin.taghelpers.BasicTextEmailHelperFactory import BasicTextEmailHelperFactory
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


